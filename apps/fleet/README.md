# Rishi Fleet and Licensing Prototype

The Phase 5 prototype provides local tenant records, device inventory, and edition-based entitlement checks.

## Usage

```sh
python3 apps/fleet/cli.py --workspace . tenant add "Acme" --edition community
python3 apps/fleet/cli.py --workspace . tenant list
python3 apps/fleet/cli.py --workspace . device add "Laptop One" --profile desktop
python3 apps/fleet/cli.py --workspace . device list
python3 apps/fleet/cli.py --workspace . license check acme local-models
```

Records are stored under `.rishi/fleet/` in the selected workspace. Editions and features are defined in `config/rishi-editions.json`.

## Safety and status

- This is a local policy prototype, not real license signing or enforcement.
- Device records are inventory metadata; no remote management connection is created.
- Centralized updates, support, backup, employee identity, and real commercial licensing remain future work.
