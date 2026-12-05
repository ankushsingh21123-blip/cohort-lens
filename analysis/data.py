import random

PLANS = ["free", "basic", "pro"]
CHANNELS = ["organic", "ads", "referral"]


def generate(n=400, seed=7):
    """Synthetic subscriber table. Churn depends on plan, sessions and support tickets."""
    rnd = random.Random(seed)
    rows = []
    for i in range(n):
        plan = rnd.choice(PLANS)
        channel = rnd.choice(CHANNELS)
        sessions = max(0, int(rnd.gauss({"free": 6, "basic": 11, "pro": 16}[plan], 4)))
        tickets = max(0, int(rnd.gauss(1.2, 1.1)))
        tenure = rnd.randint(1, 36)
        revenue = round({"free": 0, "basic": 9, "pro": 29}[plan] * (1 + 0.02 * tenure / 3), 2)
        p = 0.55 - 0.025 * sessions + 0.06 * tickets + (0.1 if channel == "ads" else 0)
        churned = 1 if rnd.random() < min(max(p, 0.02), 0.95) else 0
        rows.append({"id": i, "plan": plan, "channel": channel, "sessions": sessions,
                     "tickets": tickets, "tenure": tenure, "revenue": revenue, "churned": churned})
    return rows
