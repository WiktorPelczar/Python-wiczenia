def f(sentence):
    # W jednej linii zmieniamy spację (' ') na brak znaku ('')
    return sentence.replace(' ', '')


if __name__ == "__main__":
   print(f"Nowe zdanie to : {f('integrated development environment')}")