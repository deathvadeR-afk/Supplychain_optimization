"""
Utility functions for data generation.
"""

import random
import string
import faker
from datetime import datetime, timedelta
from typing import List

fake = faker.Faker()

def random_id(prefix="", length=8):
    return prefix + ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

def random_float(a, b, decimals=2):
    return round(random.uniform(a, b), decimals)

def random_datetime(start, end):
    """Return a random datetime between two datetime objects."""
    delta = end - start
    int_delta = delta.days * 24 * 60 * 60 + delta.seconds
    random_second = random.randrange(int_delta)
    return start + timedelta(seconds=random_second)

def random_choice_weighted(choices):
    elements, weights = zip(*choices)
    return random.choices(elements, weights=weights, k=1)[0]
