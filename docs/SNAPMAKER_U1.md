# Shake&Tune for Snapmaker U1

This branch packages Klippain Shake&Tune 6.0.0 for the Snapmaker U1 through
Bespok3d. Do not run the upstream `install.sh` on a U1: it assumes a conventional
Linux Klipper host with systemd, apt, `~/klipper`, `~/klippy-env`, and Moonraker
update-manager ownership that the U1 appliance does not provide.

## U1 adaptations

- Installs Shake&Tune as a Bespok3d-managed Klipper extra and configuration include.
- Uses the U1 firmware's existing NumPy and Matplotlib packages and bakes only the
  missing `zstandard` dependency into the package.
- Selects physical tool T0 with the U1-native `T0 A0` command before every
  Shake&Tune operation, waits for motion to settle, and verifies T0 is active.
- Supports firmware 1.6.0's automatic LIS2DW/SC7A20 identification and resolves
  the detected physical accelerometer before recording.
- Adapts recorded NumPy samples to firmware 1.6.0's restored raw-client graph
  conversion interface while retaining compatibility with the firmware 1.5.2 path.
- Adds `REGENERATE_LAST_SHAPER_GRAPHS` to rebuild graphs from the newest saved X
  and Y input-shaper measurements after an automatic graph-generation failure.
- Reports `v6.0.0 (upstream 354ee4b) - adapted for Snapmaker U1 via Bespok3d`
  with the installed package version, without requiring GitPython or a Git checkout.
- Stores graphs and optional raw data under
  `/userdata/gcodes/ShakeTune_results`, which survives reboot and firmware overlay
  refreshes.

This adaptation does not flash an MCU, replace Snapmaker's Klipper fork, edit
Moonraker's update manager, run apt, or alter `stepper.py` or
`homing_xyz_override.py`.

## Installation

1. Download the `.b3` asset from the fork's latest GitHub release.
2. Open Bespok3d Desktop and install the downloaded local package.
3. Wait for Bespok3d to finish placement and restart Klipper.
4. Confirm the console reports the U1-adapted version on the first calibration.

## First calibration

Finish or cancel any print, ensure toolhead 0 is installed, remove loose objects,
and run these commands one at a time:

```text
MEASURE_AXES_NOISE
AXES_SHAPER_CALIBRATION AXIS=all
COMPARE_BELTS_RESPONSES
```

The package selects T0 automatically. If T0 cannot be verified, it stops before
collecting accelerometer data. Review the generated graphs before changing the
Snapmaker-managed input-shaper values.

If calibration finishes without creating a graph, run
`REGENERATE_LAST_SHAPER_GRAPHS` from the console or Shake&Tune macro list. It
uses the newest saved X and Y `.stdata` files and preserves them after recovery.
If an axis graph already generated successfully, its raw data may already have
been removed unless `keep_raw_data` was enabled before calibration.

Firmware 1.6 graph conversion is detected from the calibrator's raw-data
converter, so wrapped firmware implementations are handled along with the
unwrapped API.

## Building the Bespok3d package

Run the staging script from the repository root:

```text
python scripts/stage_bespok3d.py
```

Then build the staged source at `dist/u1-klippain-shaketune` with the Bespok3d
`b3-builder`. The builder resolves `klipper_requirements.txt` for the U1 target and
bakes the ARM64 CPython dependency into the `.b3` payload.

## Updating from upstream

The `main` branch mirrors upstream. U1 work lives on `snapmaker-u1`, allowing
upstream tags to be fetched and merged deliberately while keeping the adaptation
diff reviewable.

## License

Shake&Tune and this combined adaptation are GPL-3.0-only. Modified files retain
upstream notices and identify the U1 changes. See
[`bespok3d/u1-klippain-shaketune/doc/ATTRIBUTIONS.md`](../bespok3d/u1-klippain-shaketune/doc/ATTRIBUTIONS.md)
for third-party notices.
