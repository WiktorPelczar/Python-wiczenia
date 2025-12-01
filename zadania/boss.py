def f(user_id):
    if len(user_id) != 12:
        return False
    if user_id[:2] != 'PL':
        return False
    if '*' in user_id:
        return False
    if not user_id[-10:].isdigit(): 
          return False
    if '5' in user_id[-10:]:
        return False
    return True

if __name__ == "__main__":
   print(f"Wynik jest : {f('PL133334678907')}")