import dateparser
import dateparser.search
from faster_whisper import WhisperModel


def parse_task(text):
    
    result = dateparser.search.search_dates(text) 
    if result is None:
        task = text.strip()  # если дата не найдена, оставляем весь текст как задачу
        date = 'не указано'  
        time = 'не указано'  
    else:
        task = text.replace(result[0][0], '').strip()  # удаляем дату из текста задачи
        date = result[0][1].date()  
        time = result[0][1].time()  
    return (task, date, time)  

