import asyncio
import random
import time
from dataclasses import dataclass

# Mock APIs

async def fetch_crm(phone):
    await asyncio.sleep(random.uniform(0.2, 0.4))
    return {"name": "John", "vip": True}


async def fetch_billing(phone):
    await asyncio.sleep(random.uniform(0.15, 0.35))
    
    # 10% chance of failure
    if random.random() < 0.1:
        raise TimeoutError("Billing timeout")

    return {"overdue": True}


async def fetch_tickets(phone):
    await asyncio.sleep(random.uniform(0.1, 0.3))
    return ["network_issue", "billing_issue"]


# Dataclass

@dataclass
class CustomerContext:
    crm: dict
    billing: dict
    tickets: list
    data_complete: bool
    fetch_time_ms: float


# Sequential version

async def fetch_sequential(phone):
    start = time.time()

    crm = await fetch_crm(phone)
    billing = await fetch_billing(phone)
    tickets = await fetch_tickets(phone)

    end = time.time()

    return CustomerContext(
        crm,
        billing,
        tickets,
        True,
        (end - start) * 1000
    )


# Parallel version

async def fetch_parallel(phone):
    start = time.time()

    results = await asyncio.gather(
        fetch_crm(phone),
        fetch_billing(phone),
        fetch_tickets(phone),
        return_exceptions=True
    )

    crm, billing, tickets = results

    data_complete = True

    if isinstance(billing, Exception):
        billing = None
        data_complete = False
        print("⚠️ Billing fetch failed")

    end = time.time()

    return CustomerContext(
        crm,
        billing,
        tickets,
        data_complete,
        (end - start) * 1000
    )