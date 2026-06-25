# agents/analyst_agent.py
from typing import Any, Dict
from agents.base_agent import BaseAgent
from loguru import logger
from prompts.analyst_prompt import ANALYST_SYSTEM_PROMPT


class AnalystAgent(BaseAgent):
    """Агент-аналитик"""

    def __init__(self):
        super().__init__(
            name="analyst",
            description="Анализирует требования и данные, формирует структурированный вывод",
            capabilities=["analysis", "requirements", "specification", "planning"]
        )
        self.system_prompt = ANALYST_SYSTEM_PROMPT

    def _get_thoughts(self, task: str) -> list:
        """Возвращает мысли аналитика"""
        return [
            "Анализирую входящую задачу...",
            f"Задача: {task[:100]}...",
            "Определяю ключевые требования...",
            "Формирую структуру ответа...",
            "Проверяю полноту анализа..."
        ]

    async def _process(self, task: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Обрабатывает задачу анализа"""
        logger.info(f"[{self.name}] Начинаю анализ задачи")

        # Имитация анализа
        requirements = self._extract_requirements(task)
        specifications = self._create_specification(requirements)
        action_plan = self._create_action_plan(specifications)

        result = {
            "agent": self.name,
            "requirements": requirements,
            "specifications": specifications,
            "action_plan": action_plan,
            "summary": f"Проанализировано {len(requirements)} требований, создан план из {len(action_plan)} шагов"
        }

        logger.info(f"[{self.name}] Анализ завершен")
        return result

    def _extract_requirements(self, task: str) -> list:
        """Извлекает требования из задачи"""
        # Простая имитация извлечения требований
        requirements = [
            "Понять основную цель задачи",
            "Определить входные данные",
            "Определить ожидаемый результат",
            "Выявить ограничения и требования"
        ]

        # Добавляем специфичные требования на основе ключевых слов
        if "функци" in task.lower():
            requirements.append("Реализовать функцию с заданной сигнатурой")

        if "анализ" in task.lower():
            requirements.append("Провести детальный анализ данных")

        return requirements

    def _create_specification(self, requirements: list) -> Dict[str, Any]:
        """Создает спецификацию на основе требований"""
        return {
            "functional_requirements": requirements[:3],
            "non_functional_requirements": ["Производительность", "Надежность"],
            "constraints": ["Время выполнения", "Использование памяти"]
        }

    def _create_action_plan(self, specifications: Dict[str, Any]) -> list:
        """Создает план действий"""
        return [
            "Шаг 1: Изучить требования",
            "Шаг 2: Спроектировать решение",
            "Шаг 3: Реализовать решение",
            "Шаг 4: Протестировать решение",
            "Шаг 5: Документировать результат"
        ]