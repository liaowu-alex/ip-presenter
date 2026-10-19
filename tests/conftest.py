import pytest
from backend import qwen_voice


@pytest.fixture(autouse=True)
def isolated_voice_preference(tmp_path, monkeypatch):
    """Tests must never read or alter the operator's saved voice choice."""
    monkeypatch.setattr(qwen_voice, 'PATH', tmp_path / 'runtime' / 'qwen-voice.json')
