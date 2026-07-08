def generate_progress_bar(current: int, total: int, length: int = 10) -> str:
    if total <= 0:
        return "[░░░░░░░░░░] 0%"
    progress = min(current / total, 1.0)
    filled_length = int(length * progress)
    bar = "▓" * filled_length + "░" * (length - filled_length)
    percent = int(progress * 100)
    return f"[{bar}] {percent}% ({current}/{total} XP)"
