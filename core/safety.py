FORBIDDEN_PROCESS_NAMES = [
    "System",
    "System Idle Process",
    "wininit.exe",
    "csrss.exe",
    "lsass.exe"
]


def is_safe_to_modify(process_name: str) -> bool:
    if process_name is None:
        return False

    return process_name not in FORBIDDEN_PROCESS_NAMES
