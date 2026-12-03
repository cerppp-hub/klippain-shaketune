# Shake&Tune: 3D printer analysis tools
#
# Copyright (C) 2026 Snapmaker U1 Shake&Tune adaptation contributors
# Licensed under the GNU General Public License v3.0 (GPL-3.0)
# Added for Snapmaker U1 recovery of saved input-shaper measurements in 2026.

from pathlib import Path
from typing import Optional

from ..helpers.compat import KlipperCompatibility
from ..helpers.console_output import ConsoleOutput
from ..helpers.resonance_test import testParams
from ..shaketune_process import ShakeTuneProcess

SHAPER_AXES = {'x': 'axis_X', 'y': 'axis_Y'}


def _latest_measurement(folder: Path, axis_label: str) -> Optional[Path]:
    candidates = folder.glob(f'inputshaper_*_{axis_label}.stdata')
    return max(candidates, key=lambda path: path.stat().st_mtime, default=None)


def _default_test_params(klipper_config) -> testParams:
    compatibility = KlipperCompatibility(klipper_config)
    min_freq, max_freq, accel_per_hz, hz_per_sec, sweeping_period, sweeping_accel = (
        compatibility.get_res_tester_parameters()
    )
    if sweeping_period == 0 or compatibility.has_legacy_res_tester_api():
        return testParams('PULSE-ONLY', min_freq, max_freq, accel_per_hz, hz_per_sec, None, None)
    return testParams('SWEEPING', min_freq, max_freq, accel_per_hz, hz_per_sec, sweeping_accel, sweeping_period)


def regenerate_last_shaper_graphs(gcmd, klipper_config, st_process: ShakeTuneProcess) -> None:
    creator = st_process.get_graph_creator()
    results_folder = creator.get_folder()
    measurements = {
        axis: _latest_measurement(results_folder, label)
        for axis, label in SHAPER_AXES.items()
    }
    available = [(axis, path) for axis, path in measurements.items() if path is not None]
    if not available:
        raise gcmd.error(
            'No saved X or Y input-shaper data was found. The recovery macro can only use .stdata files '
            'left behind when automatic graph generation failed.'
        )

    toolhead = klipper_config.get_printer().lookup_object('toolhead')
    toolhead_status = toolhead.get_status(klipper_config.get_printer().get_reactor().monotonic())
    scv = gcmd.get_float('SCV', default=toolhead_status['square_corner_velocity'], minval=0)
    max_smoothing = gcmd.get_float('MAX_SMOOTHING', default=None, minval=0)
    max_scale = gcmd.get_int('MAX_SCALE', default=None, minval=1)
    test_params = _default_test_params(klipper_config)
    st_config = st_process.get_st_config()
    original_keep_raw_data = st_config.keep_raw_data
    st_config.keep_raw_data = True

    try:
        for axis, measurement in available:
            output_target = measurement.with_suffix('')
            graph_path = output_target.with_suffix('.png')
            previous_mtime = graph_path.stat().st_mtime_ns if graph_path.exists() else 0
            creator.configure(scv, max_smoothing, test_params, max_scale)
            creator.define_output_target(output_target)
            ConsoleOutput.print(f'Regenerating the {axis.upper()} axis graph from {measurement.name}...')
            st_process.run(measurement)
            st_process.wait_for_completion()
            if not graph_path.is_file() or graph_path.stat().st_mtime_ns <= previous_mtime:
                raise gcmd.error(
                    f'Unable to regenerate the {axis.upper()} axis graph. Check the console for the '
                    'Shake&Tune graph-generation error.'
                )
            gcmd.respond_info(f'Regenerated {axis.upper()} axis graph: {graph_path}')
    finally:
        st_config.keep_raw_data = original_keep_raw_data

    missing_axes = [axis.upper() for axis, path in measurements.items() if path is None]
    if missing_axes:
        gcmd.respond_info(
            f'No saved data was available for {", ".join(missing_axes)}. '
            'Successful original calibrations remove their raw data unless keep_raw_data is enabled.'
        )
