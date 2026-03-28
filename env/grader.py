def grade_episode(total_reward, steps):
    # Efficiency factor (fewer steps = better)
    efficiency = max(0, 1 - (steps / 10))

    # Normalize reward between 0 and 1
    normalized = max(0, min(1, total_reward))

    # Combined score
    score = 0.7 * normalized + 0.3 * efficiency

    # Map to discrete scores (0.0 → 1.0)
    if score >= 0.85:
        return 1.0
    elif score >= 0.6:
        return 0.7
    elif score >= 0.3:
        return 0.4
    else:
        return 0.0