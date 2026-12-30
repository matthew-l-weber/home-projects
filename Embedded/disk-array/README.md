# Yocto Build Disk Array

Goal: fastest reliable local storage for Yocto builds from spare drives,
4-drive array max to start. Backend: `mdadm` for RAID, LVM on top for
flexibility. This file tracks inventory, decisions, and next steps.

Status: inventory from photos only. Build-machine specs still unknown
(SATA ports, RAM, CPU, OS disk, PSU/bays). Nothing is wired or benchmarked yet.

## 1. Inventory (transcribed from label photos)

Serials and label details transcribed 2026-12-30 — the photos are now
redundant and can be deleted from this folder.

| # | Photo | Model | Serial | Size | Type | Date | Notes |
|---|-------|-------|--------|------|------|------|-------|
| 1 | PXL_20261230_152204420.jpg | WD WD400BB-75DEA0 (Caviar) | WMAD1F960037 | 40 GB | 3.5" PATA/IDE | 2004-03-20 | Dell OEM (DP/N 01T321). 22 yrs old. Too small/old for builds |
| 2 | PXL_20261230_152250503.jpg | WD WD1600JB-00DUA3 (Caviar) | WMACK1775601 | 160 GB | 3.5" PATA/IDE | 2003-05-03 | 23 yrs old. Retro/backup only |
| 3 | PXL_20261230_152242736.jpg | WD WD1600AAJS-00L7A0 (Caviar Blue) | WMAV36611537 | 160 GB | 3.5" SATA, 8 MB cache | 2009-05-26 | WWN 50014EE0015396B7. Slow, small. Spare at best |
| 4 | PXL_20261230_152214128.jpg | WD WD5000AAKX-001CA0 (Caviar Blue) | WCAYUEK41195 | 500 GB | 3.5" SATA, 16 MB cache | 2011-09-08 | WWN 50014EE2B1024B95. Best spinner. ~110-130 MB/s seq |
| 5 | PXL_20261230_152226956.jpg | WD WD5000LPVX-22V0TT0 (Blue Mobile) | WX71EA3NJU35 | 500 GB | 2.5" SATA laptop, 5400 rpm | 2014-01-13 | WWN 50014EE6043367C2. Slow random I/O. Bulk/backup use |
| 6 | PXL_20261230_152233585.jpg | Kingston SA400S37/120G (A400) | (not on label — get via smartctl) | 120 GB | 2.5" SATA SSD | ~2018 (code 1813) | FW SBFK71E0, WWN 50026B77820E146E. DRAM-less. OK for OS or cache, small for builds |
| 7 | PXL_20261230_152221160.jpg | Crucial CT250MX500SSD1 (MX500) | 1807E10E6F43 | 250 GB | 2.5" SATA SSD, 6 Gb/s | ~2018-02 (serial code 1807) | FW M3CR010. Hand-marked "Sort of Bad?" — MUST health-check before trusting |

Rough Yocto-relevant ranking (random IOPS, the metric that matters):
MX500 (if healthy, ~50-80k) >> Kingston A400 (~30-50k new, degrades)
>> any single HDD (~100-200) > any 2-HDD RAID0 (~200-400).
Even a 4-HDD RAID0 of these disks stays roughly 100x behind one
healthy SATA SSD on random I/O. Plan around that.

## 2. Key findings

- The two SSDs decide the design, not the HDDs. Yocto `TMPDIR`
  (build/tmp) is heavy small-file random I/O and wants SSD IOPS.
- The MX500 is the best drive here but is marked suspect. Nothing is
  decided until `smartctl` + a full write/read pass clears or condemns it.
- The HDDs are mismatched in size, age, speed, and form factor. Any RAID0/10
  across mismatched members wastes space and runs at the slowest member.
- The IDE drives (40 GB + 160 GB, 2003/2004) are not build candidates:
  tiny, slow (~40-60 MB/s), shared-bus PATA, and far past expected life.
- No two HDDs make a great RAID0 pair. Closest is the two 500 GB drives,
  but 3.5" 7200 rpm + 2.5" 5400 rpm is still a mismatch.

## 3. Proposed layouts (ranked)

Layouts A-C assume the build machine has 4+ SATA ports and the OS lives
elsewhere or on one listed drive. mdadm RAID + LVM on top in A-C.
Layout D is the max-space option and lifts the 4-drive cap.

### Layout A (recommended if MX500 is healthy)

- MX500 250 GB, standalone, ext4/XFS: `TMPDIR` (the live build tree).
- Kingston 120 GB, standalone: OS or `SSTATE_DIR` + `DL_DIR`.
- 2x 500 GB HDD in mdadm RAID1: bulk store + nightly `rsync` backup of
  sstate/downloads. Capacity 500 GB, survives one disk loss.
- Shields the build from the slowest disks and keeps the SSDs doing
  what only they can do. This is the fastest option, not a 4-disk stripe.

### Layout B (if MX500 is bad)

- Kingston 120 GB as LVM cache / bcache fronting a HDD array (cache tier,
  not a striped member). Small but still absorbs metadata/small writes.
- 2x 500 GB HDD in mdadm RAID0 for build scratch (fast sequential,
  still weak random, zero redundancy — rebuildable data only), or RAID1
  if you value the time over the speed. Capacity 1 TB / 500 GB.
- 160 GB SATA as 4th drive only if a port is free: `DL_DIR` (write-once,
  rarely read). Otherwise leave it out.
- Expect roughly 2-5x longer builds than Layout A. A replacement 500 GB
  SSD would beat any HDD combination here for Yocto.

### Layout C (all-HDD fallback, not recommended for builds)

- 2x 500 GB RAID0 stripe + 160 GB SATA standalone + IDE excluded.
- Fine for bulk/scratch, poor for Yocto. Only pick this if both SSDs fail.

### Layout D (max build space — best effort from all disks)

Goal here is capacity, not speed or redundancy: the biggest usable
`/yocto` these drives can give. This lifts the 4-drive cap.

- D1, within 4 SATA ports: 2x 500 GB + 160 GB SATA pooled as one LVM
  linear (JBOD) volume = ~1.16 TB bulk, plus the MX500 250 GB standalone
  for the active build = ~1.4 TB total Yocto space. Kingston holds the OS
  or rides along if a 5th port exists.
- D2, everything: D1 + Kingston 120 GB (extra hot/test area) + both IDEs
  (+200 GB) = ~1.7 TB raw. Needs 5 SATA connections plus IDE ports or a
  controller card, power leads, and bays for 7 drives.
- Pool with LVM linear or mergerfs, NOT mdadm RAID0. RAID0 truncates every
  member to the smallest, so 500+500+160 as RAID0 yields only 160x3 =
  480 GB and any one disk loss kills the whole stripe. LVM linear gives
  the full ~1.16 TB and a dead disk takes only its own extents.
- mergerfs over per-disk ext4/XFS is the friendlier variant for disks this
  old: each drive keeps its own filesystem, you can set fill policies per
  directory, and you can pull a dying drive without LVM surgery. Either
  backing works; don't mix the two on the same disks.
- Keep the SSDs OUT of the bulk pool. A striped SSD+HDD volume runs at
  HDD speed while burning SSD wear for no gain. SSDs stay standalone:
  MX500 (if healthy) = active `TMPDIR`, Kingston = second build, test
  builds, or sstate hot copy.
- Split by heat: active build/tmp on SSD, everything bulky and cooler on
  the HDD pool — `DL_DIR`, `SSTATE_DIR` (or its mirror), finished images,
  older build dirs. Point Yocto there with `DL_DIR`/`SSTATE_DIR` in
  `local.conf` or symlinks; no single giant root filesystem needed.
- Reliability is the price: JBOD has no redundancy, and these HDDs are
  12-23 years old. Mitigations in order of preference: (1) keep anything
  irreplaceable in two places (SSD + pool, or pool + an external copy);
  (2) SnapRAID + mergerfs with one 500 GB disk as parity gives single-disk
  recovery for mostly-static sstate/downloads at the cost of ~500 GB and
  a nightly sync; (3) `rsync` the sstate hot set to the pool nightly.
- IDEs add only ~200 GB (~15%) while needing the controller card, cables,
  and trust in two 20+ year old disks. If you include them, confine them
  to re-downloadable data (a `DL_DIR` mirror) at the tail of the linear
  volume or a separate mergerfs branch, never sstate's only copy.
- Filesystem: XFS or ext4 per disk / on the linear LV, `noatime`. Expect
  HDD-class random I/O on the pool (~100-200 IOPS per disk in use) and
  single-disk sequential (~80-130 MB/s). Builds live on the SSD; the pool
  holds everything around them.

Not recommended in any layout: striping SSD + HDD together, striping
across IDE + SATA, mdadm RAID0 across mismatched sizes, or putting
unbacked-up sstate on RAID0.

## 4. Answers to the open questions

### Q3: worth adding an IDE controller card for more ports?

No. It adds the two worst drives (40/160 GB, 20+ years old) behind a
~133 MB/s shared PCI bus with extra driver/cable hassle. The ports it
gives are the wrong kind. If short on SATA ports, a cheap SATA HBA /
port card (or fewer, better drives) beats a free IDE card. Only dig out
the IDE card for retro or data-recovery use. If you find the model,
record it in AGENTS.md and move on.

### Q4: should it be all one partition?

No. One mdadm array device is fine, but carve it with LVM into separate
logical volumes / mounts. Suggested split:

- `/` (OS) — isolated so a full build can't brick boot.
- `/yocto/build` — `TMPDIR`, fastest device, `noatime`.
- `/yocto/sstate` — `SSTATE_DIR`, reliable device, easy to snapshot/rsync.
- `/yocto/downloads` — `DL_DIR`, reliable bulk, `noatime`.

Why: a runaway build filling one filesystem won't take the others down,
each mount gets the right options and backup policy, and LVM lets you
resize without rebuilding the array. GPT + 1 MiB alignment throughout.

### Q5: separate high-speed disk for downloads/sstate? RAID1 for sstate?

Yes to the fast disk, nuanced on RAID1:

- Yocto I/O splits three ways: `TMPDIR` = random-heavy (fastest disk),
  `SSTATE_DIR` = large reusable blobs (fast + reliable),
  `DL_DIR` = write-once source tarballs (reliable bulk is fine).
- So: `TMPDIR` on the MX500, `SSTATE_DIR` + `DL_DIR` on the next-best
  reliable disk (Kingston, or HDD RAID1 if the MX500 holds TMPDIR).
- RAID1 for sstate/downloads is reasonable because both HDDs are old and
  rebuilding sstate costs hours. But don't RAID1 the two mismatched SSDs
  (120 + 250 GB wastes 130 GB and chains the good SSD to a suspect one).
  Better: sstate on one healthy disk + scheduled `rsync` to the HDD RAID1.
  Real redundancy without the mismatch penalty.

## 5. mdadm vs LVM striping

- Use mdadm for the RAID itself (mature, well documented, easy to monitor
  and reshape). Use LVM on top of the md device for partitions (LVs).
- LVM's native RAID exists but has fewer guides and rougher failure
  handling than mdadm. LVM striping without mdadm is acceptable for a
  throwaway RAID0 scratch volume but gains nothing over mdadm here.
- Cache tiering (the one LVM/bcache job worth doing): if stuck on HDDs
  for builds, put the Kingston in front as `lvmcache`/`bcache`. Never
  stripe cache + backing devices as equal RAID members.
- Filesystem: ext4 or XFS, `noatime`, GPT, default mdadm chunk (512K) is
  fine; 64-256K is worth an A/B test later since Yocto is small-file
  heavy. Avoid NFS/eCryptfs/compressed overlays for the build tree.

## 6. Next steps (needs a login to the build machine)

On the machine, capture (paste output back here):

```sh
lsblk -o NAME,SIZE,TYPE,MODEL,SERIAL,MOUNTPOINT
lspci | grep -i -E 'sata|ide|storage|nvme'
free -h; nproc
df -h /
cat /etc/os-release | head -3
```

Then per candidate drive (replace sdX):

```sh
sudo smartctl -a /dev/sdX        # health, reallocated/pending sectors, SSD wear
sudo hdparm -Tt /dev/sdX         # rough cached/buffered read speed
```

If SMART passes, benchmark + surface test before trusting data to it:

```sh
sudo fio --name=randread --filename=/dev/sdX --direct=1 --rw=randread \
  --bs=4k --numjobs=4 --time_based --runtime=60 --group_reporting
# destructive write pass on HDDs only, after SMART passes:
sudo badblocks -svw -b 4096 /dev/sdX
```

Also confirm: free SATA ports and power leads, free 2.5"/3.5" bays,
RAM size (Yocto loves RAM; tmpfs for parts of TMPDIR is an option on
large-RAM machines), and whether the OS disk is separate.

## 7. Decision log

- 2026-12-30: 4-drive max, mdadm + LVM preferred. IDE out of scope for
  builds. MX500 health is the gating question. Layout A/B/C ranked above.
- 2026-12-30: added Layout D (max space): LVM-linear/mergerfs HDD pool,
  SSDs standalone. D1 fits 4 SATA ports (~1.4 TB), D2 uses all 7 drives
  (~1.7 TB raw).
