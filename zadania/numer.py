def f(numer):
    if len(numer) != 10:
        return False
    if numer[0] != 'F':
        return False
    if not numer[-9:].isdigit():
      return False
    if '0' in numer:
        return False
    return True


if __name__ == "__main__":
    print(f"Czy numer jest prawidłowy? : {f('F123556789')}")