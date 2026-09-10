# Snapmaker U1 tool selection for Shake&Tune.
# Copyright (C) 2026 Snapmaker U1 Shake&Tune adaptation contributors
# SPDX-License-Identifier: GPL-3.0-only

U1_REQUIRED_EXTRUDER = 'extruder'


def select_tool_zero(printer, gcmd, output) -> None:
    toolhead = printer.lookup_object('toolhead')
    active_extruder = toolhead.get_extruder()
    if active_extruder.get_name() == U1_REQUIRED_EXTRUDER:
        output('Shake&Tune U1: T0 is active')
        return

    active_index = getattr(active_extruder, 'extruder_index', active_extruder.get_name())
    output(f'Shake&Tune U1: selecting T0 automatically (was T{active_index})')
    gcode = printer.lookup_object('gcode')
    gcode.run_script_from_command('T0 A0')
    toolhead.wait_moves()

    selected_extruder = toolhead.get_extruder()
    if selected_extruder.get_name() != U1_REQUIRED_EXTRUDER:
        raise gcmd.error(
            'Shake&Tune requires T0 because the U1 resonance accelerometer is on toolhead 0; '
            f'automatic selection failed and {selected_extruder.get_name()} is still active'
        )
    output('Shake&Tune U1: T0 selected successfully')
