from core.system_monitor import get_system_snapshot


def decide_optimization(profile: str = "balanced"):
    snapshot = get_system_snapshot()

    cpu = snapshot["cpu_usage_percent"]
    memory_percent = snapshot["memory"]["percent"]

    decision = {
        "profile": profile,
        "actions": [],
        "reason": []
    }

    # CPU-based decisions
    if cpu > 80:
        decision["actions"].append("reduce_background_priority")
        decision["reason"].append("High CPU usage detected")

    # Memory-based decisions
    if memory_percent > 75:
        decision["actions"].append("limit_background_apps")
        decision["reason"].append("High memory usage detected")

    # Profile-based logic
    if profile == "gaming":
        decision["actions"].append("prioritize_foreground_app")
        decision["reason"].append("Gaming profile active")

    if profile == "battery":
        decision["actions"].append("lower_all_priorities")
        decision["reason"].append("Battery saver profile active")

    if not decision["actions"]:
        decision["reason"].append("System stable, no action needed")

    return decision
