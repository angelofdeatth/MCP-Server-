# tests/test_tester.py
import pytest
import asyncio
from agents.tester_agent import TesterAgent


@pytest.mark.asyncio
async def test_tester_agent_creation():
    """Тест создания агента-тестировщика"""
    agent = TesterAgent()
    assert agent.name == "tester"
    assert "testing" in agent.capabilities


@pytest.mark.asyncio
async def test_tester_execute_task():
    """Тест выполнения задачи тестировщиком"""
    agent = TesterAgent()
    task = "Протестировать функцию сортировки"

    result = await agent.execute(task, {})

    assert "test_results" in result
    assert "bugs_found" in result
    assert "report" in result
    assert "summary" in result
    assert result["test_results"]["total"] > 0


@pytest.mark.asyncio
async def test_tester_run_tests():
    """Тест прогона тестов"""
    agent = TesterAgent()

    test_results = await agent._run_tests()

    assert "total" in test_results
    assert "passed" in test_results
    assert "failed" in test_results
    assert "success_rate" in test_results
    assert test_results["total"] >= test_results["passed"] + test_results["failed"]


@pytest.mark.asyncio
async def test_tester_find_bugs():
    """Тест поиска багов"""
    agent = TesterAgent()

    bugs = agent._find_bugs()

    assert isinstance(bugs, list)
    for bug in bugs:
        assert "severity" in bug
        assert "description" in bug
        assert "line" in bug
        assert "suggestion" in bug


@pytest.mark.asyncio
async def test_tester_generate_report():
    """Тест генерации отчета"""
    agent = TesterAgent()
    test_results = {"total": 10, "passed": 8, "failed": 2, "success_rate": 80.0}
    bugs = [
        {
            "severity": "high",
            "description": "Тестовый баг",
            "line": 10,
            "suggestion": "Исправить"
        }
    ]

    report = agent._generate_report(test_results, bugs)

    assert isinstance(report, str)
    assert "ОТЧЕТ О ТЕСТИРОВАНИИ" in report
    assert "Тестовый баг" in report