from datetime import datetime


# Hard to test: the result depends on WHEN you run the test.
def is_store_open():
    now = datetime.now()
    if now.weekday() == 6:  # sunday
        return False
    return now.hour < 21
