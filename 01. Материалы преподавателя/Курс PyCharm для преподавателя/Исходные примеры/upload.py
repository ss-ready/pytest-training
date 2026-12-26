def can_upload(size_mb):
    # Размер задан целым неотрицательным числом; порог 10 МБ включён.
    return size_mb <= 10
