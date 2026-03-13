from __future__ import annotations

import logging
from unittest import mock

import pytest

# Note: We need to mock 'rich' because it might not be installed in the environment.
# Since 'sweagent.utils.log' imports 'RichHandler' from 'rich.logging' at the module level,
# we must ensure 'rich' is mocked before 'sweagent.utils.log' is imported.

@pytest.fixture(scope="module", autouse=True)
def mock_rich():
    with mock.patch.dict("sys.modules", {"rich": mock.MagicMock(), "rich.logging": mock.MagicMock()}):
        yield

@pytest.fixture
def log_module():
    # Import inside the fixture to ensure it uses the mock from the module-scoped fixture
    import sweagent.utils.log
    return sweagent.utils.log

@pytest.fixture(autouse=True)
def reset_log_globals(log_module):
    log_module._SET_UP_LOGGERS.clear()
    log_module._ADDITIONAL_HANDLERS.clear()
    yield
    log_module._SET_UP_LOGGERS.clear()
    log_module._ADDITIONAL_HANDLERS.clear()


def test_interpret_level_from_env(log_module):
    assert log_module._interpret_level_from_env(None) == logging.DEBUG
    assert log_module._interpret_level_from_env(None, default=logging.INFO) == logging.INFO
    assert log_module._interpret_level_from_env("20") == 20
    assert log_module._interpret_level_from_env("INFO") == logging.INFO
    assert log_module._interpret_level_from_env("debug") == logging.DEBUG


def test_get_logger_new(log_module):
    name = "new_logger"
    with mock.patch("sweagent.utils.log.RichHandler") as mock_handler_cls:
        mock_handler = mock.MagicMock()
        mock_handler_cls.return_value = mock_handler

        logger = log_module.get_logger(name)

        assert logger.name == name
        assert name in log_module._SET_UP_LOGGERS
        mock_handler_cls.assert_called_once()
        assert mock_handler in logger.handlers
        assert logger.propagate is False


def test_get_logger_existing(log_module):
    name = "existing_logger"
    logger1 = log_module.get_logger(name)

    with mock.patch("sweagent.utils.log.RichHandler") as mock_handler_cls:
        logger2 = log_module.get_logger(name)
        assert logger1 is logger2
        mock_handler_cls.assert_not_called()


def test_add_file_handler(tmp_path, log_module):
    log_file = tmp_path / "test.log"

    # Pre-existing logger
    logger_name = "pre_existing"
    logger = log_module.get_logger(logger_name)

    log_module.add_file_handler(log_file)

    # Check if handler was added to pre-existing logger
    assert any(isinstance(h, logging.FileHandler) and h.baseFilename == str(log_file) for h in logger.handlers)
    assert len(log_module._ADDITIONAL_HANDLERS) == 1

    # Check if handler is added to new loggers
    new_logger_name = "new_logger_with_file"
    new_logger = log_module.get_logger(new_logger_name)
    assert any(isinstance(h, logging.FileHandler) and h.baseFilename == str(log_file) for h in new_logger.handlers)
