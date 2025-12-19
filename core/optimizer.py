import psutil


SAFE_PRIORITY_LEVELS = {
    "low": psutil.IDLE_PRIORITY_CLASS,
    "below_normal": psutil.BELOW_NORMAL_PRIORITY_CLASS,
    "normal": psutil.NORMAL_PRIORITY_CLASS,
    "above_normal": psutil.ABOVE_NORMAL_PRIORITY_CLASS,
    "high": psutil.HIGH_PRIORITY_CLASS
}


def set_process_priority(pid: int, level: str) -> bool:
    if level not in SAFE_PRIORITY_LEVELS:
        return False

    try:
        proc = psutil.Process(pid)
        proc.nice(SAFE_PRIORITY_LEVELS[level])
        return True
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return False


def set_cpu_affinity(pid: int, cores: list) -> bool:
    try:
        proc = psutil.Process(pid)
        proc.cpu_affinity(cores)
        return True
    except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError):
        return False

from core.system_monitor import get_running_processes
from core.safety import is_safe_to_modify


def execute_actions(actions: list) -> dict:
    results = {}

    processes = get_running_processes(limit=10)

    for action in actions:
        results[action] = []

        if action == "reduce_background_priority":
            for proc in processes:
                if is_safe_to_modify(proc["name"]):
                    success = set_process_priority(proc["pid"], "below_normal")
                    results[action].append({
                        "process": proc["name"],
                        "success": success
                    })

        elif action == "lower_all_priorities":
            for proc in processes:
                if is_safe_to_modify(proc["name"]):
                    success = set_process_priority(proc["pid"], "low")
                    results[action].append({
                        "process": proc["name"],
                        "success": success
                    })

        elif action == "prioritize_foreground_app":
            # Placeholder — will be refined later
            results[action].append({
                "info": "Foreground prioritization scheduled"
            })

        else:
            results[action].append({
                "info": "Action not implemented"
            })

    return results
