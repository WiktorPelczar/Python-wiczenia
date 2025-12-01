# A sentence is an ordered group of words separated by spaces. Define a function f(sentence) that returns a sentence with spaces removed. Sample result:

def f(sentence):

    zdanie = ""
    for i in sentence:
        if i != " ":
            zdanie += i
    return zdanie
  
print(f"{f('dupa jest tu')}")

    