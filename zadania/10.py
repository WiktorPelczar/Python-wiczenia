def f(sentence):
    sentence = sentence.lower()
    sam = 'aeiou'
    total_count = 0

    for i in sentence:
        if i in sam:
          total_count += 1

    return total_count

if __name__ == "__main__":
    print(f"Wynik to : {f('water')}")
       

    
