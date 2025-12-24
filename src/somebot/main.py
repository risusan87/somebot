import logging
import logging.config
from pathlib import Path
import json

import dotenv

from somebot.logger import logger
from somebot import discord
from somebot.discord import client

def main():
    logger.info("Starting somebot...")