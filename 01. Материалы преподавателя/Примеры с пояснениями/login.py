def normalize_login(login):
    # По требованиям сервиса убираем пробелы по краям и приводим буквы к нижнему регистру.
    return login.strip().lower()
