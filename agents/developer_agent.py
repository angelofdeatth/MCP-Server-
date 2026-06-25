# agents/developer_agent.py
from typing import Any, Dict
from agents.base_agent import BaseAgent
from loguru import logger
from prompts.developer_prompt import DEVELOPER_SYSTEM_PROMPT
from config import OUTPUT_DIR
import asyncio


class DeveloperAgent(BaseAgent):
    """Агент-разработчик"""

    def __init__(self):
        super().__init__(
            name="developer",
            description="Реализует решения, пишет код, создает файлы",
            capabilities=["coding", "implementation", "file_creation", "refactoring"]
        )
        self.system_prompt = DEVELOPER_SYSTEM_PROMPT

    def _get_thoughts(self, task: str) -> list:
        """Возвращает мысли разработчика"""
        return [
            "Анализирую требования для реализации...",
            "Выбираю оптимальный подход...",
            "Проектирую архитектуру решения...",
            "Начинаю писать код...",
            "Проверяю корректность реализации..."
        ]

    async def _process(self, task: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Обрабатывает задачу разработки"""
        logger.info(f"[{self.name}] Начинаю реализацию задачи")

        # Генерируем псевдокод
        code = self._generate_pseudocode(task)

        # Имитация создания файла
        file_path = await self._create_code_file(code, task)

        # Вычисляем количество строк заранее (нельзя использовать \n внутри f-string выражения)
        lines_count = len(code.splitlines())

        result = {
            "agent": self.name,
            "code": code,
            "file_path": str(file_path),
            "lines_of_code": lines_count,
            "summary": f"Реализовано решение из {lines_count} строк кода"
        }

        logger.info(f"[{self.name}] Реализация завершена")
        return result

    def _generate_pseudocode(self, task: str) -> str:
        """Генерирует псевдокод на основе задачи"""
        # Простая генерация псевдокода
        task_short = task[:50]
        pseudocode = (
            f"# Псевдокод для задачи: {task_short}...\n"
            f"# Сгенерировано агентом-разработчиком\n"
            f"\n"
            f"def main():\n"
            f"    # Шаг 1: Инициализация\n"
            f"    data = initialize()\n"
            f"    \n"
            f"    # Шаг 2: Обработка данных\n"
            f"    result = process(data)\n"
            f"    \n"
            f"    # Шаг 3: Валидация результата\n"
            f"    if validate(result):\n"
            f"        return result\n"
            f"    else:\n"
            f"        raise ValueError('Результат не прошел валидацию')\n"
            f"\n"
            f"def initialize():\n"
            f"    '''Инициализация данных'''\n"
            f"    return {{}}\n"
            f"\n"
            f"def process(data):\n"
            f"    '''Обработка данных'''\n"
            f"    return data\n"
            f"\n"
            f"def validate(result):\n"
            f"    '''Валидация результата'''\n"
            f"    return result is not None\n"
            f"\n"
            f"if __name__ == '__main__':\n"
            f"    main()\n"
        )
        return pseudocode

    async def _create_code_file(self, code: str, task: str) -> str:
        """Создает файл с кодом"""
        # Генерируем имя файла
        filename = f"solution_{hash(task) % 10000}.py"
        file_path = OUTPUT_DIR / filename

        # Имитация записи файла
        await asyncio.sleep(0.2)

        # В реальном проекте здесь была бы запись файла
        # file_path.write_text(code)

        logger.info(f"[{self.name}] Создан файл: {file_path}")
        return file_path