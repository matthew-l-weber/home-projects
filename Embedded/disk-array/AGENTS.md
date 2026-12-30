# AGENTS.md — disk-array working notes

Project: optimal local RAID/LVM storage for Yocto builds from spare drives.
Companion to README.md (the design record). This file is the running
scratchpad: context, conventions, open questions, and per-drive tracking.

## Context for agents

- Workspace root is the repo root (photos + README.md + this file).
- No code yet; deliverables so far are docs and shell snippets only.
- User works interactively: proposes hardware, logs into the build machine
  separately, pastes command output back. Never assume machine access.
- Gating unknown: Crucial MX500 250 GB health (marked "Sort of Bad?").
  Layout A vs B hinges on it. Always re-check before recommending a build.
- Build machine specs unknown: SATA ports, RAM, CPU, OS disk, PSU, bays.

## Conventions

- Record every drive by photo filename + model + serial, not "the 500GB one".
- Keep README.md as the answered/decided record; keep open threads here.
- Prefer mdadm RAID + LVM-on-top + ext4/XFS. No LVM-native RAID, no ZFS/btrfs
  proposals unless the user asks. No striping across SSD/HDD or IDE/SATA.
- Performance claims must name the metric: Yocto cares about random 4k IOPS
  and metadata rate first, sequential MB/s second.
- Destructive commands (badblocks -w, mkfs, mdadm --create) get an explicit
  warning plus a placeholder device path, never a guessed /dev/sdX as fact.

## Drive tracker

| Drive | Serial | Verdict | Pending |
|-------|--------|---------|---------|
| WD400BB-75DEA0 40 GB IDE (PXL_...04420) | WMAD1F960037 | Out except Layout D2 tail (re-downloadable only) | SMART if D2 chosen |
| WD1600JB-00DUA3 160 GB IDE (PXL_...50503) | WMACK1775601 | Out except Layout D2 tail (re-downloadable only) | SMART if D2 chosen |
| WD1600AAJS-00L7A0 160 GB SATA (PXL_...42736) | WMAV36611537 | Spare / DL_DIR candidate | SMART + badblocks |
| WD5000AAKX-001CA0 500 GB SATA (PXL_...14128) | WCAYUEK41195 | RAID1 member (Layout A) | SMART + badblocks + fio |
| WD5000LPVX-22V0TT0 500 GB 2.5" (PXL_...26956) | WX71EA3NJU35 | RAID1 member (Layout A) | SMART + badblocks + fio |
| Kingston SA400S37/120G (PXL_...33585) | n/a on label — get via smartctl | OS or sstate/cache | SMART wear + fio |
| Crucial CT250MX500SSD1 (PXL_...21160) | 1807E10E6F43 | UNKNOWN — suspect | smartctl -a, full read/write test first |

## Open questions for the user

1. Build-machine capture: `lsblk`, `lspci`, `free -h`, `nproc`, `df -h /`.
2. Free SATA ports / power / bays for a 4-drive target?
3. Is the OS disk separate from these 7 drives?
4. IDE controller card model (needed only for Layout D2; record it regardless)?
5. Typical Yocto target size (full image + sstate growth) and RAM size?
6. MX500 history: why "Sort of Bad?" — errors, slowness, retired spare?

## Command snippets staging

(Keep future mdadm/LVM recipes here once the layout is chosen. Nothing
staged yet — waiting on machine specs and MX500 health.)
