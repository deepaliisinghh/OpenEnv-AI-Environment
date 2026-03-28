from dataclasses import dataclass
from typing import List, Optional, Literal

ActionType = Literal[
    "reply",
    "request_info",
    "approve_refund",
    "reject_refund",
    "escalate",
    "close"
]

@dataclass
class Order:
    order_id: int
    issue_type: str
    price: float
    delivered: bool
    customer_history: str
    difficulty: str  # easy, medium, hard

@dataclass
class State:
    order: Order
    history: List[str]
    step_count: int
    resolved: bool = False

@dataclass
class Action:
    type: ActionType
    message: Optional[str] = None