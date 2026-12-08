# Easy to test: the caller passes the time in.
# In the real app: is_store_open(datetime.now())
def is_store_open(now):
    if now.weekday() == 6:  # sunday
        return False
    return now.hour < 21
