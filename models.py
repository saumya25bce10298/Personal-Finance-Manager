from dataclasses import dataclass
from datetime import datetime

@dataclass
class Transaction:
    timestamp: datetime
    type: str          
    amount: int
    balance_after: int
    note: str = ""
