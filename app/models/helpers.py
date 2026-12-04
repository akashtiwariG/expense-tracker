import datetime as dt

def utc_now() -> dt.datetime:
    "Returns the currect UTC time"
    #return dt.datetime.utcnow()
    return dt.datetime.now(dt.UTC)