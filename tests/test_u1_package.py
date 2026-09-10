from __future__ import annotations

import ast
import importlib.util
import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = REPO_ROOT / 'bespok3d' / 'u1-klippain-shaketune'


def test_python_source_compiles() -> None:
    python_files = sorted((REPO_ROOT / 'shaketune').rglob('*.py'))
    assert python_files
    for python_file in python_files:
        ast.parse(python_file.read_text(encoding='utf-8'), filename=str(python_file))


def test_manifest_and_provenance_match() -> None:
    manifest = json.loads((PACKAGE_ROOT / 'manifest.json').read_text(encoding='utf-8'))
    assert manifest['version'] == '6.0.0-u1.5'
    assert manifest['sw_version'] == '6.0.0'
    assert manifest['source'].endswith('/tree/snapmaker-u1')
    assert manifest['install']['restart'] == ['klipper']

    version_spec = importlib.util.spec_from_file_location('u1_version', REPO_ROOT / 'shaketune' / 'version.py')
    assert version_spec is not None and version_spec.loader is not None
    version = importlib.util.module_from_spec(version_spec)
    version_spec.loader.exec_module(version)
    assert version.U1_PACKAGE_VERSION == manifest['version']
    assert version.UPSTREAM_VERSION == 'v6.0.0'
    assert version.UPSTREAM_COMMIT == '354ee4b'
    assert 'adapted for Snapmaker U1 via Bespok3d' in version.DISPLAY_VERSION


def test_no_gitpython_or_unrelated_firmware_overrides() -> None:
    config_source = (REPO_ROOT / 'shaketune' / 'shaketune_config.py').read_text(encoding='utf-8')
    helper_source = (REPO_ROOT / 'shaketune' / 'helpers' / 'common_func.py').read_text(encoding='utf-8')
    assert 'from git import' not in config_source
    assert 'from git import' not in helper_source

    tracked_names = {path.name for path in REPO_ROOT.rglob('*') if path.is_file()}
    assert 'stepper.py' not in tracked_names
    assert 'homing_xyz_override.py' not in tracked_names


def test_staging_produces_complete_source(monkeypatch, tmp_path: Path) -> None:
    script_path = REPO_ROOT / 'scripts' / 'stage_bespok3d.py'
    spec = importlib.util.spec_from_file_location('stage_bespok3d', script_path)
    assert spec is not None and spec.loader is not None
    staging = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(staging)
    monkeypatch.setattr(staging, 'STAGE_ROOT', tmp_path / 'u1-klippain-shaketune')

    staged = staging.stage()
    assert (staged / 'manifest.json').is_file()
    assert (staged / 'LICENSE').is_file()
    assert (staged / 'doc' / 'LICENSE').is_file()
    assert (staged / 'files' / 'klipper' / 'klippy' / 'extras' / 'shaketune' / 'u1_tooling.py').is_file()
