#!/usr/bin/env python3
import argparse
import importlib.util
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys

PROFILES = ("portable", "desktop", "server")


def read_optional(path):
    try:
        return Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def parse_os_release(text):
    values = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("\"", "'"):
            value = value[1:-1]
        values[key.strip()] = value
    return values


def run_json(command):
    try:
        result = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
            timeout=10,
        )
        return json.loads(result.stdout)
    except (OSError, subprocess.SubprocessError, json.JSONDecodeError):
        return None


def flatten_block_devices(devices):
    flattened = []
    for device in devices:
        flattened.append(
            {
                "name": device.get("name", ""),
                "size_bytes": device.get("size"),
                "type": device.get("type", ""),
                "mountpoint": device.get("mountpoint"),
                "read_only": device.get("ro"),
            }
        )
        flattened.extend(flatten_block_devices(device.get("children", [])))
    return flattened


def detect_block_devices():
    data = run_json(
        ["lsblk", "-J", "-b", "-o", "NAME,SIZE,TYPE,MOUNTPOINT,RO"]
    )
    if not data:
        return []
    return flatten_block_devices(data.get("blockdevices", []))


def detect_cpu():
    model = ""
    for line in read_optional("/proc/cpuinfo").splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        if key.strip() in ("model name", "Model", "Hardware", "Processor"):
            model = value.strip()
            break
    return {
        "count": os.cpu_count() or 1,
        "model": model,
        "architecture": platform.machine(),
    }


def detect_memory():
    values = {}
    for line in read_optional("/proc/meminfo").splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[1].isdigit():
            values[parts[0].rstrip(":")] = int(parts[1])
    try:
        zram_devices = sorted(
            path.name for path in Path("/sys/block").glob("zram*")
        )
    except OSError:
        zram_devices = []
    return {
        "total_mib": values.get("MemTotal", 0) // 1024,
        "swap_total_mib": values.get("SwapTotal", 0) // 1024,
        "zram_devices": zram_devices,
    }


def detect_kernel_features():
    filesystems = read_optional("/proc/filesystems")
    return {
        "zram": bool(list(Path("/sys/block").glob("zram*")))
        or Path("/sys/module/zram").exists(),
        "zswap": Path("/sys/module/zswap").exists(),
        "overlayfs": "overlay" in filesystems,
    }


def detect_gpus():
    devices = set()
    for pattern in ("/dev/dri/*", "/dev/nvidia*", "/dev/kfd"):
        devices.update(str(path) for path in Path("/").glob(pattern.lstrip("/")))
    lspci = shutil.which("lspci")
    if lspci:
        try:
            result = subprocess.run(
                [lspci],
                check=True,
                capture_output=True,
                text=True,
                timeout=10,
            )
            for line in result.stdout.splitlines():
                lowered = line.lower()
                if any(
                    label in lowered
                    for label in (
                        "vga compatible controller",
                        "3d controller",
                        "display controller",
                    )
                ):
                    devices.add(line.strip())
        except (OSError, subprocess.SubprocessError):
            pass
    return sorted(devices)


def detect_network_interfaces():
    try:
        return sorted(
            path.name
            for path in Path("/sys/class/net").iterdir()
            if path.name != "lo"
        )
    except OSError:
        return []


def detect_virtualization():
    command = shutil.which("systemd-detect-virt")
    if not command:
        return "unknown"
    try:
        result = subprocess.run(
            [command],
            check=True,
            capture_output=True,
            text=True,
            timeout=10,
        )
        return result.stdout.strip() or "none"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def detect_display():
    return bool(
        os.environ.get("DISPLAY")
        or os.environ.get("WAYLAND_DISPLAY")
        or Path("/dev/dri").exists()
    )


def module_available(module):
    try:
        return importlib.util.find_spec(module) is not None
    except (ImportError, ValueError):
        return False


def detect_driver_hints(host):
    hints = {}
    gpu_text = " ".join(host.get("gpus", [])).lower()
    if "nvidia" in gpu_text or "/dev/nvidia" in gpu_text:
        hints["nvidia-driver"] = "NVIDIA GPU or device detected"
    if host.get("gpus"):
        hints["gpu-driver"] = "GPU controller or device detected"
    if host.get("virtualization") not in ("none", "unknown", "bare"):
        hints["kvm"] = "Virtualization detected"
    if host.get("memory", {}).get("zram_devices"):
        hints["zram"] = "zram devices detected"
    if host.get("network_interfaces"):
        hints["network-firmware"] = (
            "Network interfaces detected; exact firmware depends on hardware"
        )
    return [
        {"id": identifier, "reason": reason}
        for identifier, reason in sorted(hints.items())
    ]


def detect_model_requirements(host):
    requirements = {}
    gpu_text = " ".join(host.get("gpus", [])).lower()
    memory_mib = host.get("memory", {}).get("total_mib", 0)
    architecture = host.get("architecture", "").lower()
    requirements["local-model"] = {
        "runtimes": ["llamafile", "llama.cpp"],
        "reason": "Local model runtime recommended for the rishi-agent runtime.",
    }
    if "nvidia" in gpu_text:
        requirements["nvidia-acceleration"] = {
            "runtimes": ["llama.cpp CUDA", "ONNX Runtime CUDA"],
            "reason": "NVIDIA GPU detected.",
        }
    if "intel" in gpu_text:
        requirements["openvino"] = {
            "runtimes": ["OpenVINO"],
            "reason": "Intel GPU or device detected; acceleration depends on model support.",
        }
    if "amd" in gpu_text or "advanced micro devices" in gpu_text:
        requirements["rocm"] = {
            "runtimes": ["llama.cpp ROCm", "ONNX Runtime ROCm"],
            "reason": "AMD GPU detected; use a compatible build where available.",
        }
    if memory_mib < 8192:
        requirements["slm"] = {
            "runtimes": ["llamafile", "llama.cpp CPU"],
            "reason": "Limited RAM detected; prefer a small language model.",
        }
    if architecture in ("aarch64", "arm64"):
        requirements["arm64-build"] = {
            "runtimes": ["llamafile", "llama.cpp ARM64"],
            "reason": "ARM64 architecture detected.",
        }
    return [
        {"id": identifier, **requirement}
        for identifier, requirement in sorted(requirements.items())
    ]


def detect_host():
    os_release = parse_os_release(read_optional("/etc/os-release"))
    gpus = detect_gpus()
    return {
        "os": {
            "id": os_release.get("ID", "unknown"),
            "version_id": os_release.get("VERSION_ID", "unknown"),
            "pretty_name": os_release.get("PRETTY_NAME", "unknown"),
        },
        "kernel": platform.release(),
        "architecture": platform.machine(),
        "firmware": "uefi"
        if Path("/sys/firmware/efi").exists()
        else "legacy_or_unknown",
        "cpu": detect_cpu(),
        "memory": detect_memory(),
        "block_devices": detect_block_devices(),
        "gpus": gpus,
        "network_interfaces": detect_network_interfaces(),
        "virtualization": detect_virtualization(),
        "display": detect_display() or bool(gpus),
        "kernel_features": detect_kernel_features(),
    }


def select_profile(requested, host):
    if requested != "auto":
        return requested
    virtualization = host.get("virtualization", "unknown")
    if virtualization not in ("none", "unknown", "bare"):
        return "server"
    if host.get("display"):
        return "desktop"
    if host.get("memory", {}).get("total_mib", 0) < 2048:
        return "portable"
    return "server"


def detect_component(component, kernel_features):
    detections = []
    for command in component.get("commands", []):
        path = shutil.which(command)
        if path:
            detections.append(f"command:{command}")
    for module in component.get("modules", []):
        if module_available(module):
            detections.append(f"module:{module}")
    kernel = component.get("kernel")
    if kernel and kernel_features.get(kernel):
        detections.append(f"kernel:{kernel}")
    if detections:
        state = "present"
    elif component.get("commands") or component.get("modules") or kernel:
        state = "missing"
    else:
        state = "unknown"
    return {
        "id": component["id"],
        "name": component["name"],
        "category": component["category"],
        "state": state,
        "detections": detections,
        "notes": component.get("notes", ""),
    }


def select_base_os(profile, host):
    if profile == "portable" or host.get("memory", {}).get("total_mib", 0) < 2048:
        return "alpine"
    return "debian"


def build_manifest(catalog, profile, host, profile_selection):
    kernel_features = host.get("kernel_features", {})
    components = []
    for component in catalog.get("components", []):
        detected = detect_component(component, kernel_features)
        detected["recommended_for_profile"] = profile in component.get(
            "profiles", []
        )
        components.append(detected)
    return {
        "schema_version": 1,
        "profile": profile,
        "profile_selection": profile_selection,
        "base_os": select_base_os(profile, host),
        "first_boot": {
            "profile": profile,
            "base_os": select_base_os(profile, host),
            "mode": "read_only",
        },
        "host": host,
        "driver_hints": detect_driver_hints(host),
        "installation": {"mode": "recommend_only", "auto_install": False},
        "model_requirements": detect_model_requirements(host),
        "components": components,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Detect Rishi_AI_OS host capabilities without changing the system."
    )
    parser.add_argument(
        "--profile",
        choices=("auto",) + PROFILES,
        default="auto",
        help="Deployment profile; auto uses a read-only heuristic.",
    )
    parser.add_argument("--catalog", help="Path to the component catalog JSON.")
    parser.add_argument("--output", help="Write the JSON manifest to this path.")
    args = parser.parse_args()
    catalog_path = (
        Path(args.catalog)
        if args.catalog
        else Path(__file__).resolve().parents[1] / "config" / "rishi-components.json"
    )
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        host = detect_host()
        profile = select_profile(args.profile, host)
        profile_selection = "explicit" if args.profile != "auto" else "heuristic"
        manifest = build_manifest(catalog, profile, host, profile_selection)
        output = json.dumps(manifest, indent=2) + "\n"
        if args.output:
            Path(args.output).write_text(output, encoding="utf-8")
        else:
            sys.stdout.write(output)
    except (OSError, json.JSONDecodeError, KeyError) as error:
        parser.exit(1, f"error: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
