# agents/tester_agent.py
from typing import Any, Dict
from agents.base_agent import BaseAgent
from loguru import logger
from prompts.tester_prompt import TESTER_SYSTEM_PROMPT
import asyncio
import random


class TesterAgent(BaseAgent):
    """Агент-тестировщик"""

    def __init__(self):
        super().__init__(
            name="tester",
            description="Тестирует код, находит баги, формирует отчеты",
            capabilities=["testing", "debugging", "bug_detection", "reporting"]
        )
        self.system_prompt = TESTER_SYSTEM_PROMPT

    def _get_thoughts(self, task: str) -> list:
        """Возвращает мысли тестировщика"""
        return [
            "Анализирую код для тестирования...",
            "Составляю план тестирования...",
            "Запускаю модульные тесты...",
            "Проверяю граничные случаи...",
            "Формирую отчет о тестировании..."
        ]

    async def _process(self, task: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Обрабатывает задачу тестирования"""
        logger.info(f"[{self.name}] Начинаю тестирование")

        # Имитация прогона тестов
        test_results = await self._run_tests()

        # Имитация поиска багов
        bugs = self._find_bugs()

        # Формируем отчет
        report = self._generate_report(test_results, bugs)

        result = {
            "agent": self.name,
            "test_results": test_results,
            "bugs_found": bugs,
            "report": report,
            "summary": f"Прогнано {test_results['total']} тестов, найдено {len(bugs)} багов"
        }

        logger.info(f"[{self.name}] Тестирование завершено")
        return result

    async def _run_tests(self) -> Dict[str, Any]:
        """Имитирует прогон тестов"""
        await asyncio.sleep(0.5)

        total_tests = random.randint(10, 20)
        passed_tests = total_tests - random.randint(0, 3)
        failed_tests = total_tests - passed_tests

        return {
            "total": total_tests,
            "passed": passed_tests,
            "failed": failed_tests,
            "success_rate": (passed_tests / total_tests) * 100
        }

    def _find_bugs(self) -> list:
        """Имитирует поиск багов"""
        possible_bugs = [
            {
                "severity": "high",
                "description": "Отсутствует проверка на None в функции process()",
                "line": 15,
                "suggestion": "Добавить проверку: if data is None: raise ValueError()"
            },
            {
                "severity": "medium",
                "description": "Не обрабатываются исключения при валидации",
                "line": 22,
                "suggestion": "Обернуть в try-except блок"
            },
            {
                "severity": "low",
                "description": "Отсутствует документация для вспомогательных функций",
                "line": 25,
                "suggestion": "Добавить docstrings"
            }
        ]

        # Случайным образом выбираем баги
        num_bugs = random.randint(0, 3)
        return random.sample(possible_bugs, min(num_bugs, len(possible_bugs)))

    def _generate_report(self, test_results: Dict, bugs: list) -> str:
        """Генерирует отчет о тестировании"""
        report_lines = [
            "=" * 50,
            "ОТЧЕТ О ТЕСТИРОВАНИИ",
            "=" * 50,
            "",
            f"Всего тестов: {test_results['total']}",
            f"Пройдено: {test_results['passed']}",
            f"Провалено: {test_results['failed']}",
            f"Успешность: {test_results['success_rate']:.1f}%",
            "",
            "=" * 50,
            "НАЙДЕННЫЕ БАГИ",
            "=" * 50,
        ]

        if bugs:
            for i, bug in enumerate(bugs, 1):
                report_lines.extend([
                    "",
                    f"Баг #{i} [{bug['severity'].upper()}]",
                    f"Описание: {bug['description']}",
                    f"Строка: {bug['line']}",
                    f"Рекомендация: {bug['suggestion']}"
                ])
        else:
            report_lines.append("\nБаги не обнаружены! ✅")

        report_lines.extend([
            "",
            "=" * 50,
            "РЕКОМЕНДАЦИИ",
            "=" * 50,
            "Исправить найденные баги перед деплоем",
            "Добавить дополнительные тесты для граничных случаев",
            "Провести code review"
        ])

        return "\n".join(report_lines)