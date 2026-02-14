from passlib.hash import bcrypt

def hash_password(p):
    return bcrypt.hash(p)

def verify_password(p, h):
    return bcrypt.verify(p, h)
