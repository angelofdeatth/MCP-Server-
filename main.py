# main.py
import uvicorn
from loguru import logger

from core.mcp_server import MCPServer
from agents.analyst_agent import AnalystAgent
from agents.developer_agent import DeveloperAgent
from agents.tester_agent import TesterAgent
from config import SERVER_HOST, SERVER_PORT


def main():
    """Точка входа - запуск MCP-сервера"""
    logger.info("Запуск MCP-сервера с агентной архитектурой...")

    # Создаем сервер
    server = MCPServer()

    # Создаем агентов
    agents = [
        AnalystAgent(),
        DeveloperAgent(),
        TesterAgent()
    ]

    # Регистрируем агентов как инструменты
    server.register_agent_tools(agents)

    logger.info(f"Сервер запущен на http://{SERVER_HOST}:{SERVER_PORT}")
    logger.info("Доступные эндпоинты:")
    logger.info("  GET  /          - Информация о сервере")
    logger.info("  GET  /tools     - Список доступных инструментов")
    logger.info("  POST /mcp       - MCP-протокол (универсальный)")
    logger.info("  POST /task      - Отправка задачи оркестратору")

    # Запускаем сервер
    uvicorn.run(
        server.app,
        host=SERVER_HOST,
        port=SERVER_PORT,
        log_level="info"
    )


if __name__ == "__main__":
    main()