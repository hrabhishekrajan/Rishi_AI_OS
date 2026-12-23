# Bootstrap Detection

The Phase 1 bootstrap tool is a read-only host inventory and requirements manifest generator.

## Safety

- It does not install packages.
- It does not load or install drivers.
- It does not partition or format disks.
- It does not configure K3s, Firecracker, containerd, or cloud credentials.
- It does not build or flash an ISO.
- The only write is the optional JSON output file selected with `--output`.

## Usage

```sh
./scripts/rishi-bootstrap.sh
```

Or invoke the detector directly:

```sh
python3 scripts/rishi_detect.py --profile auto
uv run --no-project scripts/rishi_detect.py --profile desktop --output /tmp/rishi-requirements.json
```

Profiles are `portable`, `desktop`, and `server`. The default `auto` mode uses a heuristic based on virtualization, display/GPU detection, and RAM. Explicit profile selection is recommended for installation images.

## Manifest

The JSON manifest contains:

- `host`: OS, kernel, architecture, firmware, CPU, memory, block devices, GPUs, network interfaces, virtualization, display, and kernel features.
- `driver_hints`: conservative follow-up requirements for detected NVIDIA/GPU hardware, virtualization, zram, and network interfaces. Exact driver packages still depend on the base OS.
- `installation`: `recommend_only` mode with automatic installation disabled.
- `model_requirements`: device-aware local model, SLM, multimodal, and accelerator recommendations.
- `components`: the state of each catalog entry, including model runtimes, gateways, memory, observability, deployment, and framework integrations.
- `profile`: the selected deployment profile.
- `profile_selection`: `explicit` or `heuristic`.
- `base_os`: the recommended base (`alpine` for portable profiles or hosts with less than 2048 MiB RAM, otherwise `debian`).
- `first_boot`: a read-only profile and base-OS recommendation; it does not configure or modify the host.

Component states are:

- `present`: at least one configured command, Python module, or kernel feature was detected.
- `missing`: a detection method exists, but nothing was detected.
- `unknown`: no concrete detection method is defined yet.

`recommended_for_profile` indicates whether the component is recommended for the selected profile. Detection does not prove full feature availability. For example, eStargz and LazyPull still require containerd stargz snapshotter configuration.

## Component catalog

The catalog is in [config/rishi-components.json](../config/rishi-components.json). It covers:

- Bun, SQLite, CPython, uv, Node.js, and WASM runtimes.
- ONNX, ONNX Runtime, and OpenVINO.
- Podman, Skopeo, Buildah, containerd, nerdctl, K3s, and Firecracker.
- eStargz and LazyPull.
- zram, zstd, zswap, rclone, union filesystems, and Syncthing.
- Sandbox tools, Perplexity integration candidates, FOSS workers, computer use, Cloudflare agents, Vercel agents, and FOSS tool stacks.
- llamafile, llama.cpp, Bifrost, LiteLLM, local models, multimodal models, and SLMs.
- Vellum assistant memory, Tencent Hy-Memory 2.0, HyAgent, and Weave.
- Pinokio, Coolify, Dokploy, Hermes Agent, smolagents, PocketFlow, and IronClaw.

Names are normalized where the request used informal spelling. Perplexity, FOSS worker, computer-use, Cloudflare, and Vercel entries are integration candidates; no unsupported standard CLI is assumed.

## Next implementation step

A separate, explicitly approved installer or image builder must map the manifest to base OS packages, driver packages, runtime installation, and boot image creation. That step is not included in this detector.
