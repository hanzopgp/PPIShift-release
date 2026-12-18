"""Final additions: exact current artwork and numeric input contracts."""
from pathlib import Path
import importlib.util
import json


def test_final_paper_assets_and_exact_baselines():
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location('verify_final', root / 'scripts/verify_final.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.verify()['status'] == 'PASS'


def test_sampler_matches_frozen_serialized_fixture():
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location('verify_sampler', root / 'scripts/verify_sampler.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    expected = json.loads((root / 'tests/fixtures/sampler_expected.json').read_text())
    assert json.loads(json.dumps(module.fixture())) == expected

