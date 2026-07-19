from art import logo


MORSE_CODE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "!": "-.-.--",
    "'": ".----.", '"': ".-..-.", "/": "-..-.", "(": "-.--.", ")": "-.--.-",
    "&": ".-...", ":": "---...", ";": "-.-.-.", "=": "-...-", "+": ".-.-.",
    "-": "-....-", "_": "..--.-", "@": ".--.-.",
    " ": "/",
}


def encode(text):
    morse = ""
    for character in text.upper():
        if character in MORSE_CODE:
            morse += MORSE_CODE[character] + " "
        else:
            morse += character + " "
    return morse.strip()


def decode(morse):
    text = ""
    for code in morse.split():
        for character in MORSE_CODE:
            if MORSE_CODE[character] == code:
                text += character
    return text


print(logo)
print("Welcome to the Text to Morse Code Converter!")

should_continue = True
while should_continue:
    direction = input(
        "Type 'encode' to convert text into Morse Code, type 'decode' to convert Morse Code into text:\n").lower()
    if direction == "encode":
        text = input("Type your message:\n")
        print(f"Here is your message in Morse Code:\n{encode(text)}")
    elif direction == "decode":
        morse = input(
            "Type the Morse Code (separate letters with a space and words with a '/'):\n")
        print(f"Here is your message in plain text:\n{decode(morse)}")
    else:
        print("Invalid input. Please type 'encode' or 'decode'.")

    restart = input(
        "Type 'yes' if you want to go again. Otherwise type 'no':\n").lower()
    if restart == "no":
        should_continue = False
        print("Goodbye!")
