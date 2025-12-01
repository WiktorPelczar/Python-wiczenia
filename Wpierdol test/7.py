def f(email):
    if len(email) < 8:
        return False
    if '@' not in email:
        return False
    return True


if __name__ == "__main__":
    print(f"Email jest poprawny? : {f('wiktorpelczar@gmail.com')}")