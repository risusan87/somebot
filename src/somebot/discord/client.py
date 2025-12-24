
from pathlib import Path
import aiofiles

import discord
import dotenv

from somebot.ai import agent

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message: discord.Message):
        agent_decision = await agent.analyze(message)
        #await message.channel.send(response)

intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run(token=dotenv.get_key(dotenv.find_dotenv(), "DISCORD_BOT_TOKEN"))
