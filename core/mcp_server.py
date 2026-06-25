# core/mcp_server.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any, Dict, List
from loguru import logger
import json

from core.tool_registry import ToolRegistry
from core.orchestrator import Orchestrator


class MCPRequest(BaseModel):
    """Запрос к MCP-серверу"""
    method: str
    params: Dict[str, Any] = {}


class MCPResponse(BaseModel):
    """Ответ от MCP-сервера"""
    result: Any = None
    error: str = None


class MCPServer:
    """MCP-сервер с агентной архитектурой"""

    def __init__(self):
        self.app = FastAPI(title="MCP Server with Agent Architecture")
        self.tool_registry = ToolRegistry()
        self.orchestrator = Orchestrator(self.tool_registry)

        self._setup_routes()
        logger.info("MCP-сервер инициализирован")

    def _setup_routes(self):
        """Настраивает маршруты API"""

        @self.app.get("/")
        async def root():
            """Корневой эндпоинт"""
            return {
                "name": "MCP Server with Agent Architecture",
                "version": "1.0.0",
                "status": "running"
            }

        @self.app.get("/tools")
        async def list_tools():
            """Возвращает список доступных инструментов"""
            return self.tool_registry.list_tools()

        @self.app.post("/mcp")
        async def mcp_endpoint(request: MCPRequest):
            """Основной эндпоинт MCP-протокола"""
            try:
                if request.method == "orchestrate":
                    # Оркестратор обрабатывает запрос пользователя
                    result = await self.orchestrator.handle_request(
                        request.params.get("task", ""),
                        request.params.get("context", {})
                    )
                    return MCPResponse(result=result)
                else:
                    # Прямой вызов инструмента
                    result = await self.tool_registry.call_tool(
                        request.method,
                        **request.params
                    )
                    return MCPResponse(result=result)
            except Exception as e:
                logger.error(f"Ошибка при обработке запроса: {e}")
                return MCPResponse(error=str(e))

        @self.app.post("/task")
        async def handle_task(task: str, context: Dict[str, Any] = {}):
            """Упрощенный эндпоинт для отправки задач"""
            try:
                result = await self.orchestrator.handle_request(task, context)
                return {"success": True, "result": result}
            except Exception as e:
                logger.error(f"Ошибка при обработке задачи: {e}")
                return {"success": False, "error": str(e)}

    def register_agent_tools(self, agents: List):
        """Регистрирует агентов как MCP-инструменты"""
        for agent in agents:
            self.tool_registry.register_tool(
                name=agent.name,
                handler=agent.execute,
                metadata={
                    "description": agent.description,
                    "type": "agent",
                    "capabilities": agent.capabilities
                }
            )
            logger.info(f"Агент '{agent.name}' зарегистрирован как инструмент")