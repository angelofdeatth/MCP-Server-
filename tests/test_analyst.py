# tests/test_analyst.py
import pytest
import asyncio
from agents.analyst_agent import AnalystAgent


@pytest.mark.asyncio
async def test_analyst_agent_creation():
    """Тест создания агента-аналитика"""
    agent = AnalystAgent()
    assert agent.name == "analyst"
    assert "analysis" in agent.capabilities


@pytest.mark.asyncio
async def test_analyst_execute_task():
    """Тест выполнения задачи аналитиком"""
    agent = AnalystAgent()
    task = "Разработать функцию для анализа данных"

    result = await agent.execute(task, {})

    assert "requirements" in result
    assert "specifications" in result
    assert "action_plan" in result
    assert "summary" in result
    assert len(result["requirements"]) > 0
    assert len(result["action_plan"]) > 0


@pytest.mark.asyncio
async def test_analyst_extract_requirements():
    """Тест извлечения требований"""
    agent = AnalystAgent()
    task = "Разработать функцию для обработки данных"

    requirements = agent._extract_requirements(task)

    assert isinstance(requirements, list)
    assert len(requirements) > 0
    assert any("функци" in req.lower() for req in requirements)


@pytest.mark.asyncio
async def test_analyst_create_specification():
    """Тест создания спецификации"""
    agent = AnalystAgent()
    requirements = ["Требование 1", "Требование 2", "Требование 3"]

    spec = agent._create_specification(requirements)

    assert "functional_requirements" in spec
    assert "non_functional_requirements" in spec
    assert "constraints" in spec