from flask_jwt_extended import verify_jwt_in_request
from functools import wraps

def login_required(fn):
    @wraps(fn)
    def wrapper(*a, **kw):
        verify_jwt_in_request()
        return fn(*a, **kw)
    return wrapper
