from types import SimpleNamespace
from unittest.mock import AsyncMock
from aiogram.exceptions import TelegramNetworkError
from aiogram.methods import SendMessage

import pytest
import handlers.start as start

@pytest.mark.asyncio
async def test_start_without_categories(monkeypatch):
    # Mock CATEGORIES to be empty
    monkeypatch.setattr(start, "CATEGORIES", {})

    # Create a mock message object
    mock_message = SimpleNamespace()
    mock_message.answer = AsyncMock()

    # Call the start function
    await start.start(mock_message)

    # Assert that the answer method was called with the expected message
    mock_message.answer.assert_awaited_once_with(
        "Категории мест не найдены. Повторите попытку позднее."
    )

@pytest.mark.asyncio
async def test_start():

    # Create a mock message object
    mock_message = SimpleNamespace()
    mock_message.answer = AsyncMock()

    # Call the start function
    await start.start(mock_message)

    # Assert that the answer method was called with the expected message
    mock_message.answer.assert_awaited_once()

    args = mock_message.answer.await_args.args
    kwargs = mock_message.answer.await_args.kwargs

    assert "Здравствуйте" in args[0]
    assert kwargs["reply_markup"] is not None

@pytest.mark.asyncio
async def test_start_networkerror(caplog):

    mock_message = SimpleNamespace()
    mock_message.answer = AsyncMock()

    mock_message.answer.side_effect = TelegramNetworkError(
        method=SendMessage(chat_id=1, text="test"),
        message="Network error"
    )

    await start.start(mock_message)

    assert "Не удалось отправить приветствие." in caplog.text