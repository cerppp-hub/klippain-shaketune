# Attributions and copyright notices

| Component | Copyright and author | Licence | Relationship to this package |
| --- | --- | --- | --- |
| Klippain Shake&Tune 6.0.0 | Copyright Félix Boisselier (Frix-x) and contributors | GPL-3.0-only | Source based on upstream tag `v6.0.0`, commit `354ee4be6db218715239f7b9411c2c37fdea23dd` |
| Snapmaker U1 adaptation | Copyright (C) 2026 Snapmaker U1 Shake&Tune adaptation contributors | GPL-3.0-only | Modifies version reporting and command startup; adds U1 configuration, packaging, tests, and documentation |
| python-zstandard 0.23.0 | Copyright (c) 2016 Gregory Szorc | BSD-3-Clause | Baked into release packages by b3-builder for CPython 3.11 ARM64; its licence travels with its wheel metadata |

The U1 adaptation is a modified version of Shake&Tune. Modified source files retain their upstream notices and carry an additional modification notice. The entire combined Shake&Tune adaptation is distributed under GPL-3.0-only, matching upstream.

NumPy and Matplotlib are runtime requirements but are not shipped by this package. The Snapmaker U1 firmware already provides them for its stock resonance calibration tools.
