# Module 04.4 - Functions: Composition & Scope, Closures & First-Class Functions

## EXERCISE 39 - Early Return
def validate_user(username, password, is_active):
    if not username or not isinstance(username, str) or not username.strip():
        return "Missing username"
    if not password or not isinstance(password, str) or not password.strip():
        return "Missing password"
    if not is_active or not isinstance(is_active, bool):
        return "Account inactive"
    return "Valid user"

validate_user('','','')
# 'Missing username'
validate_user(' ',' ',' ')
# 'Missing username'
validate_user('name',123,' ')
# 'Missing password'
validate_user('name','123',' ')
# 'Account inactive'
validate_user('name','123',123)
# 'Account inactive'
validate_user('name','123',False)
# 'Account inactive'
validate_user('name','123',None)
# 'Account inactive'
validate_user('name','123',True)
# 'Valid user'
