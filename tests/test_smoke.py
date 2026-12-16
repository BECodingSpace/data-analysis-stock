import pytest

from stock_analysis import MAX_UNIVERSE_SYMBOLS, __version__
from stock_analysis.config import Settings


def test_package_constants() -> None:
    assert __version__ == "0.1.0"
    assert MAX_UNIVERSE_SYMBOLS == 48


def test_settings_reads_tiingo_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TIINGO_API_KEY", "abc123")
    settings = Settings.from_env(load_dotenv_file=False)
    assert settings.require_tiingo_api_key() == "abc123"


@pytest.mark.parametrize("value", [None, "", "   "])
def test_missing_tiingo_key_raises(monkeypatch: pytest.MonkeyPatch, value: str | None) -> None:
    if value is None:
        monkeypatch.delenv("TIINGO_API_KEY", raising=False)
    else:
        monkeypatch.setenv("TIINGO_API_KEY", value)
    settings = Settings.from_env(load_dotenv_file=False)
    with pytest.raises(ValueError, match="TIINGO_API_KEY"):
        settings.require_tiingo_api_key()
