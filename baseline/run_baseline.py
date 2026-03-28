import random
from env.environment import EcommerceEnv
from env.models import Action
from env.grader import grade_episode

def policy(state):
    # Simple rule-based agent
    if not state["delivered"]:
        return Action("approve_refund", "auto")

    if state["price"] > 5000:
        return Action("escalate", "high value")

    return Action("reject_refund", "policy")

def run():
    env = EcommerceEnv("data/orders.json")

    random.seed(42)
    scores = []

    for _ in range(20):
        state = env.reset(seed=42)
        total_reward = 0
        steps = 0
        done = False

        while not done:
            action = policy(state)
            state, reward, done, _ = env.step(action)
            total_reward += reward
            steps += 1

        score = grade_episode(total_reward, steps)
        scores.append(score)

    print("Reproducible Avg Score:", sum(scores)/len(scores))

if __name__ == "__main__":
    run()