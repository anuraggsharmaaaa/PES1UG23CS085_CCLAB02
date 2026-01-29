import sqlite3
from threading import Lock

_db_connection = None
_db_lock = Lock()

def get_db():
    global _db_connection
    if _db_connection is None:
        _db_connection = sqlite3.connect("fest.db", check_same_thread=False)
        _db_connection.row_factory = sqlite3.Row
    return _db_connection