# agents/base_agent.py
from abc import ABC, abstractmethod
from typing import Any, Dict
import asyncio
from loguru import logger

from config import AGENT_DELAY


class BaseAgent(ABC):
    """Базовый класс для всех агентов"""

    def __init__(self, name: str, description: str, capabilities: list):
        self.name = name
        self.description = description
        self.capabilities = capabilities

    @abstractmethod
    async def _process(self, task: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Основная логика обработки задачи (должна быть реализована в наследниках)"""
        pass

    async def execute(self, task: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Выполняет задачу агента"""
        logger.info(f"[{self.name}] Получена задача: {task}")

        # Имитация "размышлений" агента
        await self._think(task)

        # Имитация задержки работы
        await asyncio.sleep(AGENT_DELAY)

        # Выполняем основную логику
        result = await self._process(task, context or {})

        logger.info(f"[{self.name}] Задача выполнена")
        return result

    async def _think(self, task: str):
        """Имитация процесса размышления агента"""
        thoughts = self._get_thoughts(task)

        for thought in thoughts:
            logger.info(f"[{self.name}] 💭 {thought}")
            await asyncio.sleep(0.3)

    @abstractmethod
    def _get_thoughts(self, task: str) -> list:
        """Возвращает список "мыслей" агента (должно быть реализовано в наследниках)"""
        pass