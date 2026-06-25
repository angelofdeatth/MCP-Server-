# tests/test_developer.py
import pytest
import asyncio
from agents.developer_agent import DeveloperAgent


@pytest.mark.asyncio
async def test_developer_agent_creation():
    """Тест создания агента-разработчика"""
    agent = DeveloperAgent()
    assert agent.name == "developer"
    assert "coding" in agent.capabilities


@pytest.mark.asyncio
async def test_developer_execute_task():
    """Тест выполнения задачи разработчиком"""
    agent = DeveloperAgent()
    task = "Реализовать функцию сортировки"

    result = await agent.execute(task, {})

    assert "code" in result
    assert "file_path" in result
    assert "lines_of_code" in result
    assert "summary" in result
    assert len(result["code"]) > 0
    assert result["lines_of_code"] > 0


@pytest.mark.asyncio
async def test_developer_generate_pseudocode():
    """Тест генерации псевдокода"""
    agent = DeveloperAgent()
    task = "Создать функцию для обработки данных"

    code = agent._generate_pseudocode(task)

    assert isinstance(code, str)
    assert "def main():" in code
    assert "def process" in code
    assert len(code) > 100


@pytest.mark.asyncio
async def test_developer_create_file():
    """Тест создания файла"""
    agent = DeveloperAgent()
    code = "print('Hello, World!')"
    task = "Тестовая задача"

    file_path = await agent._create_code_file(code, task)

    assert file_path is not None
    assert str(file_path).endswith(".py")