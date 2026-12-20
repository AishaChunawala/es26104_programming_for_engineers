def simple_interest(p: float, r: float = 5.0, t: float = 1.0) -> float:
    return (p * r * t) / 100


print("Default (5%, 1 yr):", simple_interest(10000))
print("Custom (8%, 2 yrs):", simple_interest(10000, r=8.0, t=2.0))
