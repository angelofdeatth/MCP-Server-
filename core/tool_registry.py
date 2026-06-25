# core/tool_registry.py
from typing import Dict, Callable, Any
from loguru import logger


class ToolRegistry:
    """Реестр MCP-инструментов (агентов)"""

    def __init__(self):
        self._tools: Dict[str, Callable] = {}
        self._metadata: Dict[str, Dict[str, Any]] = {}

    def register_tool(self, name: str, handler: Callable, metadata: Dict[str, Any] = None):
        """Регистрирует инструмент"""
        self._tools[name] = handler
        self._metadata[name] = metadata or {}
        logger.info(f"Зарегистрирован инструмент: {name}")

    def get_tool(self, name: str) -> Callable:
        """Получает инструмент по имени"""
        if name not in self._tools:
            raise ValueError(f"Инструмент '{name}' не найден")
        return self._tools[name]

    def list_tools(self) -> Dict[str, Dict[str, Any]]:
        """Возвращает список всех инструментов с метаданными"""
        return {name: self._metadata.get(name, {}) for name in self._tools.keys()}

    async def call_tool(self, name: str, **kwargs) -> Any:
        """Вызывает инструмент с параметрами"""
        if name not in self._tools:
            raise ValueError(f"Инструмент '{name}' не найден")

        handler = self._tools[name]
        logger.info(f"Вызов инструмента: {name} с параметрами: {kwargs}")

        result = await handler(**kwargs)

        logger.info(f"Инструмент {name} вернул результат")
        return result