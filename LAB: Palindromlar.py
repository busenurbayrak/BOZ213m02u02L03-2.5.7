text = input("Metin girin: ")

clean_text = text.replace(" ", "").lower()

if len(clean_text) > 0 and clean_text == clean_text[::-1]:
    print("It's a palindrome")
else:
    print(text)
