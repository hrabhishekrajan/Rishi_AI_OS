# Rishi Portable Image Prototype

The Phase 4 portable image prototype generates a reproducible image layout with persistence and recovery metadata.

## Usage

```sh
python3 apps/portable/cli.py layout --output /tmp/rishi-image --profile portable
python3 apps/portable/cli.py iso --output /tmp/rishi-image
```

The layout command writes files under the selected output directory and creates `rishi/image-manifest.json` with SHA-256 hashes.

The ISO command requires `xorriso` and writes an ISO next to the output directory. It does not flash or partition a device.

## Safety

- No disk flashing or partitioning is implemented.
- Persistence and recovery files are metadata only.
- ISO creation is a separate explicit command.
- Hardware compatibility and recovery behavior still require testing on real devices.

## Status

Reproducible layout, persistence metadata, recovery metadata, and optional ISO builder are implemented. A bootable Rishi OS image, persistent USB mounting, and recovery testing remain future work.
