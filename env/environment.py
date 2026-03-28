import json
import random
from env.models import State, Action, Order
from env.reward import compute_reward

class EcommerceEnv:
    def __init__(self, data_path):
        with open(data_path) as f:
            self.orders = [Order(**o) for o in json.load(f)]
        self.state_obj = None

    def reset(self, difficulty=None, seed=42):
        random.seed(seed)

        pool = self.orders
        if difficulty:
            pool = [o for o in pool if o.difficulty == difficulty]

        order = random.choice(pool)

        self.state_obj = State(
            order=order,
            history=[],
            step_count=0
        )
        return self.state()

    def state(self):
        s = self.state_obj
        return {
            "issue": s.order.issue_type,
            "price": s.order.price,
            "delivered": s.order.delivered,
            "history": s.history,
            "steps": s.step_count
        }

    def step(self, action: Action):
        s = self.state_obj

        s.step_count += 1
        s.history.append(f"{action.type}:{action.message}")

        reward, done = compute_reward(s, action)

        if done:
            s.resolved = True

        return self.state(), reward, done, {}