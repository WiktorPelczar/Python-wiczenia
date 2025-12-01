def f(sentence):
    new_sentence = ''
    
    for i in sentence:
        if i != ' ':
          new_sentence += i
    return new_sentence

if __name__ == "__main__":
   print(f"Nowe zdanie to : {f('integrated development environment')}")

   