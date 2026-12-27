# SP Discord Bot
A rudimentary Discord bot built with discord.py that can join a voice channel, play audio and reply to messages. A starting point instead of making a bot from scratch.

### Feature List
- Replies `pong` to `ping`.
- Joins a voice channel on the first voice activity, plays a short audio clip, then leaves.
- Plays the clip at a lowered volume.

## Quick Start
1. Install Python, then run `pip install "discord.py[voice]"`
2. Install FFmpeg
3. Create an application at the [Discord Developer Portal](https://discord.com/developers/applications/), turn on the Message Content intent and invite it with the `bot` scope
4. Open `DiscordBot.py` and fill in `guild_name`, `vc_name` and `token`
5. Put an audio file named `alert.mp4` in the same folder
6. Run `python DiscordBot.py`

> [!IMPORTANT]
> Never commit your real bot token.
