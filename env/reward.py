def compute_reward(state, action):
    order = state.order
    reward = 0.0
    done = False

    # Small reward for taking useful actions
    if action.type == "reply":
        reward += 0.1

    if action.type == "request_info":
        reward += 0.2

    # Refund decisions
    if action.type == "approve_refund":
        if not order.delivered:
            reward += 1.0   # correct
        else:
            reward -= 0.5   # wrong
        done = True

    if action.type == "reject_refund":
        if order.delivered:
            reward += 0.7
        else:
            reward -= 0.7
        done = True

    # Escalation logic
    if action.type == "escalate":
        if order.difficulty == "hard":
            reward += 0.8
        else:
            reward -= 0.4
        done = True

    # Efficiency penalty
    if state.step_count > 4:
        reward -= 0.2

    return reward, done