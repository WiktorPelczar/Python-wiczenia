def f(palindrome):
    
    odwórcony = palindrome[::-1]

    if palindrome == odwórcony:
        return True
    else:
        return False
     
     
if __name__ == "__main__":
    print(f"Wynik to : {f('dupa')}")