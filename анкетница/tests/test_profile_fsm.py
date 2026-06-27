import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock

from bot.handlers import profile


class ProfileFSMTests(unittest.IsolatedAsyncioTestCase):
    async def test_validate_and_store_updates_state_with_selected_field(self) -> None:
        self.assertTrue(hasattr(profile, "PROFILE_FIELD_NAME"))
        self.assertTrue(hasattr(profile, "PROFILE_FIELD_MINECRAFT_NAME"))
        self.assertTrue(hasattr(profile, "PROFILE_FIELD_AGE"))
        self.assertTrue(hasattr(profile, "PROFILE_FIELD_ABOUT"))

        state = AsyncMock()
        state.update_data = AsyncMock()
        state.set_state = AsyncMock()
        message = SimpleNamespace(answer=AsyncMock())

        await profile._validate_and_store(message, state, profile.PROFILE_FIELD_NAME, "Аня")

        state.update_data.assert_awaited_once_with(**{profile.PROFILE_FIELD_NAME: "Аня"})
        state.set_state.assert_awaited_once_with(None)
        message.answer.assert_awaited_once()


if __name__ == "__main__":
    unittest.main()
