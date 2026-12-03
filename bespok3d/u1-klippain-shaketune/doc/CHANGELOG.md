# Changelog

## 6.0.0-u1.6 - 2026-12-03

- Add `REGENERATE_LAST_SHAPER_GRAPHS` to rebuild the latest saved X and Y input-shaper graphs after graph-generation failures.
- Preserve source `.stdata` files while regenerating, so recovery can be repeated.
- Report missing axis data clearly when a prior successful graph already removed its raw measurements.
- Detect firmware 1.6 raw-client conversion by the presence of `_array_from_raw`, including wrapped implementations, so saved NumPy samples are adapted before graph processing.

## 6.0.0-u1.5 - 2026-09-10

- Adapt decoded NumPy measurements to firmware 1.6.0's restored raw accelerometer-client interface.
- Preserve the direct NumPy path used by firmware 1.5.2 and compatible upstream Klipper versions.
- Fix X and Y graph generation failing with `numpy.ndarray` missing the `msgs` attribute.

## 6.0.0-u1.4 - 2026-09-10

- Support Snapmaker U1 firmware 1.6.0's `sensor_accelerometer_identify` wrapper.
- Resolve either identified LIS2DW or SC7A20 sensor before starting a Shake&Tune measurement.
- Use the detected physical sensor's axis mapping during axes-map calibration.
- Report a focused sensor-identification error instead of the wrapper's missing `start_internal_client` attribute.

## 6.0.0-u1.3 - 2026-08-12

- Automatically select physical tool T0 through the U1-native `T0 A0` command before every Shake&Tune operation.
- Verify T0 became active and stop safely instead of measuring with the wrong tool if selection fails.
- Preserve upstream GPL-3.0-only licensing, mark modified files, and document the b3-builder-baked BSD-3-Clause python-zstandard dependency.

## 6.0.0-u1.2 - 2026-08-12

- Replace runtime GitPython version discovery with deterministic package-baked provenance.
- Report `v6.0.0 (upstream 354ee4b) - adapted for Snapmaker U1 via Bespok3d` in calibration notifications and graph metadata.
- Declare the wrapped upstream software version separately in Bespok3d metadata.

## 6.0.0-u1.1 - 2026-08-10

- Package upstream Klippain Shake&Tune 6.0.0 at commit `354ee4be6db218715239f7b9411c2c37fdea23dd`.
- Add a Snapmaker U1 configuration using persistent result storage.
- Use Bespok3d placement, offline dependency handling, restart, rollback, and uninstall.
- Reuse the U1 firmware's NumPy and Matplotlib packages to avoid replacing its stock resonance stack.
- Add U1 API compatibility and package-content verification.
