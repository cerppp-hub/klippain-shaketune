#!/usr/bin/env python3
"""Assemble the canonical U1 source into a b3-builder input directory."""

from __future__ import annotations

import shutil
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PACKAGE_SOURCE = REPO_ROOT / 'bespok3d' / 'u1-klippain-shaketune'
STAGE_ROOT = REPO_ROOT / 'dist' / 'u1-klippain-shaketune'


def stage() -> Path:
    if STAGE_ROOT.exists():
        shutil.rmtree(STAGE_ROOT)

    shutil.copytree(PACKAGE_SOURCE, STAGE_ROOT)
    shaketune_destination = STAGE_ROOT / 'files' / 'klipper' / 'klippy' / 'extras' / 'shaketune'
    shutil.copytree(REPO_ROOT / 'shaketune', shaketune_destination)
    shutil.copy2(REPO_ROOT / 'LICENSE', STAGE_ROOT / 'LICENSE')
    shutil.copy2(REPO_ROOT / 'LICENSE', STAGE_ROOT / 'doc' / 'LICENSE')
    shutil.copy2(REPO_ROOT / 'docs' / 'SNAPMAKER_U1.md', STAGE_ROOT / 'doc' / 'README.md')
    return STAGE_ROOT


if __name__ == '__main__':
    print(stage())
