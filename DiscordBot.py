
import discord
import asyncio

import discord
import time

#define N printf("\n")
#define S printf
from discord.ext import tasks
from discord.ext import commands
import asyncio
#from PyNaCl import Asuncion
guild_name = 'x'
vc_name = 'x'
txt_channel_1='x'
txt_channel_2='x'
token = 'x'
class done_manager:
    pass
#for reference; used the python package at the buttom for discord api, then implemented it? (i forget how if i did)
def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
i = 0 #probably can delete safely
class data_global:

    async def on_ready(self):
        client_name = 0

class spooky_kabuki_client(discord.Client):
    async def on_ready(self):
        print('Logged on as', self.user)
        channel_debug = discord.utils.get(client.get_all_channels(), guild__name=guild_name, name='txt_channel_2')
        for i in range(2):
            await channel_debug.send('--------+--------')
        await channel_debug.send('debug loaded succesfully.')
        data_global.client_name = client

        channel_txt = discord.utils.get(client.get_all_channels(), guild__name=guild_name, name='txt_channel_1')
        channel_voice = discord.utils.get(client.get_all_channels(), guild__name=guild_name, name='vc_name')

    async def on_message(self, message):
        # don't respond to ourselves
        if message.author == self.user:
            return
        if message.content == 'ping':
            await message.channel.send('pong')

## matters starts here:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        done_manager.done = 0
        # an attribute we can access from our task
        self.counter = 0
    async def setup_hook(self) -> None:
        # start the task to run in the background
        self.my_background_task.start()
    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id})')
        print('------')

    @tasks.loop(seconds=2)  # task runs every 60 seconds

    async def my_background_task(self):
        pass
    async def on_voice_state_update(self, user, channel_start, channel_end):
            channel_voice = discord.utils.get(client.get_all_channels(), guild__name=guild_name, name=vc_name)
            if done_manager`.done == 0:
                client_yeah = await discord.VoiceChannel.connect(channel_voice)
                client_yeah.play(discord.FFmpegPCMAudio("alert.mp4"))
                my_volume = 50
                volume_total = (my_volume)*0.00025
                client_yeah.source = discord.PCMVolumeTransformer(client_yeah.source, volume = volume_total)
                await asyncio.sleep(7)
                await client_yeah.disconnect()
                done_manager.done = 1
    async def done(self):
        await asyncio.sleep(99999)

    @my_background_task.before_loop
    async def before_my_task(self):
        await self.wait_until_ready()  # wait until the bot logs in

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True
client = spooky_kabuki_client(intents=intents)

client.run(token)


