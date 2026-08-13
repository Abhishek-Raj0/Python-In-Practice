def validate_age(years):
    # Raise ValueError with the right message; otherwise return years
    pass
    if years < 0:
        raise ValueError("age must be non-negative")
    if years > 150:
        raise ValueError("age too large")
    return years

years = int(input())
try:
    validate_age(years)
    print("age ok")
except ValueError as e:
    print(e)