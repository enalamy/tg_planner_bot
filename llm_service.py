import requests
from datetime import date, timedelta

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:7b"


def structure_note_with_llm(text: str) -> str:
    today = date.today()
    tomorrow = today + timedelta(days=1)
    day_after_tomorrow = today + timedelta(days=2)
    prompt = f"""
Ты планировщик задач. Извлеки задачи из текста и верни их в формате ниже.

Сегодня: {today}
Завтра: {tomorrow}
Послезавтра: {day_after_tomorrow}

Формат ответа (строго):
Задача 1: <задача>
Дата: <дд.мм.гггг или "не указано">
Время: <чч:мм или "не указано">
Дедлайн: <дд.мм.гггг или "не указано">

Если задач несколько — повтори блок для каждой.
Не добавляй ничего лишнего. Только этот формат.
Дата и Дедлайн всегда одинаковые — ставь одно и то же значение в оба поля.
Если Дата не указана явно, ставь её равной Дедлайну. Если Дата указана явно — используй её.
Текст задачи переписывай дословно, не перефразируй.
В поле 'Задача' пиши только само действие, без дат и времени и слов вроде 'завтра', 'утром', 'вечером' и так далее.

Текст пользователя: {text}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    return data["response"].strip()

# if __name__ == "__main__":
#     result = structure_note_with_llm(
#         "послезавтра в 11 20 записаться к врачу и вечером забрать кошку от бабушки"
#     )
#     print(result)