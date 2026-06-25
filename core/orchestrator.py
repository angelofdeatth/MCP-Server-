# core/orchestrator.py
from typing import Any, Dict
from loguru import logger
import asyncio
from datetime import datetime

from core.tool_registry import ToolRegistry
from config import LOG_FILE, LOG_LEVEL


class Orchestrator:
    """Оркестратор - главный управляющий агент"""

    def __init__(self, tool_registry: ToolRegistry):
        self.tool_registry = tool_registry

        # Настраиваем логирование
        logger.add(
            LOG_FILE,
            level=LOG_LEVEL,
            rotation="10 MB",
            retention="7 days"
        )

        self.transaction_log = []
        logger.info("Оркестратор инициализирован")

    async def handle_request(self, task: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Обрабатывает запрос пользователя"""
        transaction_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

        logger.info(f"[{transaction_id}] Получена задача: {task}")
        self._log_transaction(transaction_id, "RECEIVED", task)

        try:
            # Разбиваем задачу на подзадачи
            subtasks = await self._decompose_task(task, context or {})
            logger.info(f"[{transaction_id}] Задача разбита на {len(subtasks)} подзадач")

            # Выполняем подзадачи
            results = {}
            for subtask in subtasks:
                agent_name = subtask["agent"]
                agent_task = subtask["task"]

                logger.info(f"[{transaction_id}] Выполнение подзадачи агентом '{agent_name}'")
                self._log_transaction(transaction_id, "DELEGATE", f"{agent_name}: {agent_task}")

                result = await self.tool_registry.call_tool(
                    agent_name,
                    task=agent_task,
                    context=context or {}
                )

                results[agent_name] = result
                self._log_transaction(transaction_id, "RESULT", f"{agent_name}: {str(result)[:200]}")

            # Собираем итоговый результат
            final_result = await self._synthesize_results(task, results)

            logger.info(f"[{transaction_id}] Задача выполнена успешно")
            self._log_transaction(transaction_id, "COMPLETED", "Задача выполнена")

            return {
                "transaction_id": transaction_id,
                "task": task,
                "subtasks": subtasks,
                "agent_results": results,
                "final_result": final_result
            }

        except Exception as e:
            logger.error(f"[{transaction_id}] Ошибка при выполнении задачи: {e}")
            self._log_transaction(transaction_id, "ERROR", str(e))
            raise

    async def _decompose_task(self, task: str, context: Dict[str, Any]) -> list:
        """Разбивает задачу на подзадачи для агентов"""
        logger.info("Анализ задачи для декомпозиции...")
        await asyncio.sleep(0.5)  # Имитация анализа

        # Простая логика декомпозиции
        subtasks = []

        # Всегда начинаем с аналитика
        subtasks.append({
            "agent": "analyst",
            "task": f"Проанализировать требования: {task}",
            "order": 1
        })

        # Если задача связана с разработкой
        if any(keyword in task.lower() for keyword in ["разработ", "код", "функци", "програм"]):
            subtasks.append({
                "agent": "developer",
                "task": f"Реализовать решение на основе анализа: {task}",
                "order": 2
            })

            # Добавляем тестировщика
            subtasks.append({
                "agent": "tester",
                "task": "Протестировать реализованное решение",
                "order": 3
            })
        else:
            # Если задача аналитическая, добавляем только аналитика
            pass

        logger.info(f"Создано {len(subtasks)} подзадач")
        return subtasks

    async def _synthesize_results(self, task: str, results: Dict[str, Any]) -> str:
        """Синтезирует результаты от всех агентов в итоговый ответ"""
        logger.info("Синтез результатов от агентов...")
        await asyncio.sleep(0.3)

        summary_parts = []

        if "analyst" in results:
            summary_parts.append(f"📊 Анализ: {results['analyst'].get('summary', 'Нет данных')}")

        if "developer" in results:
            summary_parts.append(f"💻 Разработка: {results['developer'].get('summary', 'Нет данных')}")

        if "tester" in results:
            summary_parts.append(f"🧪 Тестирование: {results['tester'].get('summary', 'Нет данных')}")

        final_summary = "\n".join(summary_parts)

        return f"✅ Задача выполнена: {task}\n\n{final_summary}"

    def _log_transaction(self, transaction_id: str, action: str, details: str):
        """Логирует транзакцию"""
        log_entry = {
            "transaction_id": transaction_id,
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "details": details
        }
        self.transaction_log.append(log_entry)
        logger.debug(f"Transaction log: {log_entry}")