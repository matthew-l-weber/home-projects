# Atomic Pi

Working notes and setup for my Atomic Pi board. This is a living doc and grows as the project does.

## What it is

The Atomic Pi is a surplus x86 single-board computer built around an Intel Atom x5-Z8350 quad-core processor. It was originally the Kuri robot controller from Mayfield Robotics, repurposed by Digital Loggers. Production is discontinued, so expect BIOS and driver quirks on newer distros.

Best bought as a bundle with a power/breakout board rather than bare. Typical pricing is around $55 new (board only), or $39.99 used with a power breakout board, adapter, and 64GB SD card on eBay (plus shipping where listed).

## Specs

| Area | Details |
|---|---|
| CPU | Intel Atom x5-Z8350, quad-core, up to 1.92 GHz |
| GPU | Intel HD graphics, 480 MHz |
| RAM | 2 GB DDR3L-1600 |
| Storage | 16 GB eMMC, microSD slot (up to 256 GB) |
| Ethernet | Gigabit (RTL8111G) |
| USB | 1x USB 3.0, USB 2.0 header/pin connector |
| Video | Full HDMI |
| Wireless | Dual-band Wi-Fi (RT5572 with IPX antenna connectors), Bluetooth 4.0 |
| Sensors | Bosch BNO055 9-axis IMU/compass |
| Audio | XMOS audio with Class-D amp |
| Headers | 26-pin power/GPIO header, TTL serial debug |

## Power and gotchas

- Needs 5V: at least 2.4A per DLI's getting-started guide, 4A recommended for full load (~4–15W typical).
- Power goes in via the underside 26-pin connector (CN18) or a breakout board. There is no standard barrel jack on the bare board, so mind polarity before applying power.
- Pin 1 is nearest the SD card slot at the board edge. +5V on odd pins 3, 5, 7, 9, 11, 13; GND on even pins 2, 4, 6, 8, 10, 12, 14. Use at least two pins per rail (e.g. 3+5 for +5V, 6+8 for GND), 26AWG wire, and confirm the supply is regulated 5V.
- Sourcing note: the DLI PDFs couldn't be opened directly from here (blocked network), so this pinout comes from search snippets of the official docs. Verify against apigettingstarted.pdf before wiring power.
- GPIO is 3.3V logic. Don't apply 5V to GPIO pins.
- Antennas aren't always included; check the bundle.
- Discontinued board, so newer distros may need workarounds for BIOS/driver quirks. Record any found here.

## Hardware docs

- [Atomic Pi hardware docs (DLI)](https://digital-loggers.com/api.html) — start here.
- [Getting started / powering (PDF)](https://www.digital-loggers.com/apigettingstarted.pdf)
- [Tips (PDF)](https://www.digital-loggers.com/pitips.pdf)
- [Connector functions (PDF)](https://www.digital-loggers.com/apcon.pdf)
- [FAQs](https://www.digital-loggers.com/api_faqs.html)
- [DLI downloads / OS images](https://www.digital-loggers.com/downloads/index.html#API_IMAGES)
- [Community pinout collection (PDF)](https://gopher.envs.net/aussies.space/d/~freet/collected_files/AtomicPi_Pinouts.pdf) — marked "accuracy not guaranteed", so cross-check with the DLI docs.

## GPIO snapshot

From the DLI user guide via search snippets; verify before use.

- 6 user GPIOs on the 26-pin connector (ISH_GPIO_0/1/2 on pins 24/25/26, ISH_GPIO_3/4/7 on pins 18/19/20), able to run I2C or SPI bus masters.
- The BNO055 IMU hangs off I2C2. DLI's images ship a Python lib at `/usr/lib/python/dist-packages/atomicpi.py`.

## Sensible uses

- Cheap x86 target node: deploy prebuilt binaries, run light Docker services.
- Log from the onboard BNO055 9-axis IMU.
- Test x86_64 Linux images.
- Not for: local builds or local inference. The 2GB RAM wall and missing modern instruction sets rule those out.

## Alternatives

- A used Intel N100 mini-PC (around $140–$200 on eBay with 8–16GB RAM and NVMe storage, e.g. the Brenuc N6m N100 12GB) removes the RAM wall and adds modern instruction sets.
- Per the Home Assistant Facebook group, catching a 16GB/512GB N100 deal near $114–$126 is strong value.
- Used 1-liter business micros (per outside advice; pricing corroborated by current eBay listings): Dell OptiPlex 3060/7060 Micro (i5-8500T, 16GB RAM, NVMe, ~$130–$175) or Lenovo ThinkCentre M720q Tiny (adds a PCIe slot, ~$150–$250). Standard power brick, upgradable RAM and storage, far more headroom than the Pi.
- The reliability argument against Pi-as-main-host: 2GB soldered RAM vs Ubiquiti's 2GB minimum for the controller host alone, 16GB eMMC vs Docker image churn, and 5V-over-pin-header power. See Decisions.

## This repo

- [README.md](README.md) — this file: board notes, setup, and status.
- [AGENTS.md](AGENTS.md) — working conventions for AI agents in this folder.
- [inventory.md](inventory.md) — commands to run on the old box, with space to paste the outputs.

Setup scripts, configs, and OS notes will land here as the project takes shape.

## BIOS notes

- AMI UEFI-only firmware with no legacy/MBR/CSM boot. Boot media needs GPT plus a valid EFI System Partition or it won't show as a boot target. Corroborated by DLI user-guide quotes in two independent sources; not yet verified on this board.
- Press Del or Tab at the splash screen for setup and boot order. Unverified.
- Possible reboot-hang fix: Chipset -> South Bridge -> SCMC support, switch ACPI mode to PCI. Unverified, so try it only if `sudo reboot` hangs; the kernel `reboot=` parameter is the fallback.

## Plan: container hosting migration

- Source: small ~2012 machine that keeps failing. Containers to migrate: UniFi controller and OctoPrint. Still to gather: data/volume sizes and peak RAM — run the commands in [inventory.md](inventory.md) and paste the outputs back. The UniFi controller is the crux: Ubiquiti's minimum is 2GB RAM for the controller host alone, which is the Pi's entire memory, so the old box's numbers decide whether the Pi can carry it.
- Target: Atomic Pi as container host running Ubuntu Server, tuned for minimal writes (tmpfs where possible, heavy-write paths on the SD card).
- Storage layout under review: option A is live OS on microSD with an OS backup image on eMMC; option B flips it (slim live OS on the 16GB eMMC, Docker data-root/volumes and backups on a high-endurance microSD card). Leaning B; see Decisions.
- Docker sketch (per outside advice): point the data-root or persistent volumes at the SD card (or a USB 3.0 drive later), and cap logs with max-size and max-file in `/etc/docker/daemon.json`.
- Open questions: power solution, container volume sizes, and whether the Pi must spoof the old box's MAC to keep its IP so the UniFi controller keeps working (vs just updating the DHCP reservation).

## Status

- [x] Decide the use case for this board → container hosting, migrated off the failing ~2012 box
- [ ] Decide host hardware (Atomic Pi vs used 1L mini-PC) — pending inventory numbers
- [ ] Inventory the old box (containers known: UniFi + OctoPrint; still need OS, data sizes, peak RAM)
- [ ] Decide storage layout (option A: SD-live vs option B: eMMC-live)
- [x] Pick an OS/distro → Ubuntu Server, tuned for minimal writes
- [ ] Resolve UniFi IP continuity (spoof old MAC vs update DHCP reservation)
- [ ] Sort out the power solution (breakout board?)
- [ ] First boot and baseline notes

## Decisions

- 2026-12-30: Storage layout under review. Original idea was live OS on microSD with a post-setup OS backup image on eMMC. Outside advice favors flipping it (slim live OS on the 16GB eMMC, volumes and backups on microSD) because soldered eMMC handles constant small random writes from container logs and overlay layers better than a removable card, while the SD card stays healthy holding occasional snapshots and is easy to pull and read elsewhere if the board dies. Leaning toward the flipped layout; final call pending volume sizes.
- 2026-12-30: Ubuntu Server as the OS, tuned for minimal writes (tmpfs mounts where possible, heavy-write paths on the SD card). Exact tuning list TBD at install time. Not yet tested.
- 2026-12-30: Host hardware under review. Outside advice says skip the Pi as main host in favor of a used 1L mini-PC, and Ubiquiti's 2GB minimum for the controller host alone (the Pi's whole RAM) supports the skepticism. Options: Pi as main host if the inventory shows a small enough footprint, mini-PC as main host with the Pi as secondary (OctoPrint node, backup target), or a split (UniFi on mini-PC, OctoPrint on Pi). Call pending inventory numbers.
