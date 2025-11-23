import os
from datetime import datetime
from typing import List

from models import Transaction

Bal_F = "balance.txt"
TRANS_F = "transactions.txt"


def init_storage() -> None:
    if not os.path.exists(Bal_F):
        open(Bal_F, "w").write("0")

    if not os.path.exists(TRANS_F):
        open(TRANS_F, "a").close()


def load_balance() -> int:
    try:
        with open(Bal_F, "r") as f:
            return int(f.read().strip())
    except:
        return 0


def save_balance(balance: int) -> None:
    with open(Bal_F, "w") as f:
        f.write(str(balance))


def append_transaction(tx: Transaction) -> None:
    with open(TRANS_F, "a") as f:
        f.write(
            f"{tx.timestamp.isoformat()}|{tx.type}|{tx.amount}|{tx.balance_after}|{tx.note}\n"
        )


def load_transaction() -> List[Transaction]:
    txs = []
    if not os.path.exists(TRANS_F):
        return txs

    with open(TRANS_F, "r") as f:
        for line in f:
            parts = line.strip().split("|")
            if len(parts) < 4:
                continue

            ts, ttype, amt, bal, *note = parts
            note_text = "|".join(note)
            txs.append(
                Transaction(
                    timestamp=datetime.fromisoformat(ts),
                    type=ttype,
                    amount=int(amt),
                    balance_after=int(bal),
                    note=note_text,
                )
            )
    return txs
