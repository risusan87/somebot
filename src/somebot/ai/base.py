
# Ok fine let me use API the "ez" inference

import asyncio

from openai import OpenAI
import dotenv
from discord import Message

from somebot import project_root
from somebot.logger import logger
from somebot.ai.tools import to_openai_tool
from somebot.ai.memory.tools import memory_retrieval, memory_storage

class OpenRouterClient:
    """
    Wrapper for OpenRouter API interactions using the OpenAI Python SDK.
    """
    api_base = "https://openrouter.ai/api/v1"

    def __init__(self, api_key: str, model: str):
        """
        Very descriptive documentation goes here :)
        
        :param api_key: Must be a valid OpenRouter API key.
        :type api_key: str
        :param model: Model to use for inferences. Refer to OpenRouter documentation for available models.
        :type model: str
        """
        self._client = OpenAI(
            api_key=api_key,
            base_url=self.api_base,
        )
        self._conversation = []
        self._model = model

    @property
    def conversation(self) -> list:
        return self._conversation
    
    @property
    def model(self) -> str:
        return self._model
    
    @model.setter
    def model(self, model: str):
        self._model = model
    
    def single_turn_inference(self, system_prompt: str, prompt: str, tools: list = []) -> str:
        """
        Performs an inference.
        Does not take conversation history into account.
        """
        one_time_conversation = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
        response = self._client.chat.completions.create(
            model=self._model,
            messages=one_time_conversation,
            tools=tools,
            reasoning_effort="high"
        )
        logger.debug(f"Response:\n\n{response.choices[0].message.reasoning}\n\n{response.choices[0].message.content}\n\n")
        return response.choices[0].message.content

class SomebotAgent:
    """
    Absolute representation of the AI agent for Somebot.
    """
    def __init__(self):
        self._lock = asyncio.Lock()
        with open(project_root / "data" / "agent" / "system.txt", "r") as f:
            self._agent_system_prompt = f.read()
        self._agent = OpenRouterClient(
            api_key=dotenv.get_key(dotenv.find_dotenv(), "OPENROUTER_API"),
            model="openai/gpt-oss-120b:free"
        )
        self._tools = [
            memory_retrieval,
            memory_storage,
        ]
        self._tools, self._reference = to_openai_tool(self._tools)

    async def analyze(self, msg: Message) -> 'AgentDecision':
        async with self._lock:
            author = msg.author.name
            message = msg.clean_content
            response = self._agent.single_turn_inference(
                system_prompt=self._agent_system_prompt,
                prompt=message,
                tools=self._tools
            )
            return AgentDecision(
                action="send_message",
                action_input=f"Author: {author}\nMessage: {message}"
            )
    
    def _send_message(self, msg: str):
        return f"Message sent: {msg}"
    
class AgentDecision:
    """
    Represents a decision made by the SomebotAgent.
    """
    def __init__(self, action: str, action_input: str):
        self.action = action
        self.action_input = action_input