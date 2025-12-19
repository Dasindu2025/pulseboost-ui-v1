import psutil
import time


def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


def get_memory_usage():
    mem = psutil.virtual_memory()
    return {
        "total": round(mem.total / (1024 ** 3), 2),
        "used": round(mem.used / (1024 ** 3), 2),
        "percent": mem.percent
    }


def get_running_processes(limit=10):
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Sort by CPU usage
    processes = sorted(
        processes,
        key=lambda p: p['cpu_percent'] or 0,
        reverse=True
    )

    return processes[:limit]


def get_system_snapshot():
    return {
        "cpu_usage_percent": get_cpu_usage(),
        "memory": get_memory_usage(),
        "top_processes": get_running_processes()
    }

import psutil


def get_system_stats():
    return {
        "cpu": psutil.cpu_percent(interval=0.5),
        "ram": psutil.virtual_memory().percent
    }
