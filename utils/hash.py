from passlib.hash import bcrypt

def hash_pass(p):
    return bcrypt.hash(p)

def verify_pass(p,h):
    return bcrypt.verify(p,h)
