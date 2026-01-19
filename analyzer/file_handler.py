def read_log_file(filepath):
    """
    Generator to read large log files line by line
    """
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            for line in file:
                yield line.strip()
    except FileNotFoundError:
        raise FileNotFoundError(f"Log file not found: {filepath}")
