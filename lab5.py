def анализировать_лог(файл_лога):
    """Анализирует лог-файл и подсчитывает количество ERROR и WARNING."""
    error_count = 0
    warning_count = 0
    
    with open(файл_лога, 'r', encoding='utf-8') as f:
        for строка in f:
            if "ERROR" in строка:
                error_count += 1
            if "WARNING" in строка:
                warning_count += 1
    
    return {
        "ERROR": error_count,
        "WARNING": warning_count
    }


# Пример использования
if __name__ == "__main__":
    статистика = анализировать_лог("log.txt")
    print(f"ERROR: {статистика['ERROR']}")
    print(f"WARNING: {статистика['WARNING']}")
