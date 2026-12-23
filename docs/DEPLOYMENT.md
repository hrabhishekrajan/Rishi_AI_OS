# Deployment Profiles

Rishi_AI_OS should support the same runtime across portable, desktop, and server environments.

## 1. Hardware detection

At first boot, the bootstrap layer should detect and record:

- CPU architecture;
- firmware mode;
- RAM;
- disk and USB targets;
- GPU or AI accelerators;
- network interfaces;
- available boot media.

Detection must be read-only by default. Installation or partitioning requires explicit confirmation.

The current implementation is `scripts/rishi_detect.py`, which writes a JSON host and component manifest. See [BOOTSTRAP.md](BOOTSTRAP.md).

## 2. Portable USB

Goals:

- boot from a USB pendrive;
- run without modifying the host OS by default;
- optionally persist user files and agent state on the USB device;
- support recovery and rollback.

Non-goals for the first portable image:

- automatic host disk partitioning;
- unattended installation;
- unbounded writes to removable media.

## 3. Desktop and laptop

Goals:

- full installation on internal storage;
- desktop workspace and productivity apps;
- local AI services;
- updates and rollback;
- optional cloud sync.

## 4. Server and VPS

Goals:

- headless boot;
- agent runtime and APIs;
- scheduled or event-driven workers;
- local and cloud model routing;
- minimal attack surface;
- remote management through authenticated interfaces only.

## 5. Profile selection

The bootstrap layer should map detected hardware to a profile:

| Detection | Candidate profile |
| --- | --- |
| Boot from USB, limited RAM | Portable lightweight |
| Internal disk, desktop hardware | Desktop |
| Headless, network available | Server / VPS |
| GPU or accelerator available | Desktop + local AI acceleration |

Final profile selection should be confirmable by the user.
