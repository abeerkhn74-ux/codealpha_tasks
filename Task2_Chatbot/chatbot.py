
import datetime
import random

# Greeting responses
greetings = [
    "Hello! Nice to meet you.",
    "Hey there! How are you?",
    "Hi! Great to see you.",
    "Hello! What are you doing today?"
]

# Welcome message
print("================================")
print("       Welcome to ChatBot!")
print("================================")

print("Hello! I am your Python chatbot.")
print("You can chat with me.")
print("Type 'bye' to end the conversation.")

# Get user's name
name = input("\nWhat is your name? ")
print("Nice to meet you, " + name + "!")

# Chatbot conversation
while True:

    user_message = input("\nYou: ").strip().lower()

    if user_message == "hello" or user_message == "hi":
        print("ChatBot:", random.choice(greetings))

    elif user_message == "how are you":
        print("ChatBot: I am doing great! Thanks for asking.")

    elif user_message == "what is your name":
        print("ChatBot: My name is Python ChatBot.")

    elif user_message == "who created you":
        print("ChatBot: I was created using Python.")

    elif user_message == "good morning":
        print("ChatBot: Good morning! Have a productive day.")

    elif user_message == "thank you":
        print("ChatBot: You're welcome!")

    elif user_message == "what can you do":
        print("ChatBot: I can chat with you and answer basic questions.")

    elif user_message == "tell me a joke":
        print("ChatBot: Why do programmers prefer dark mode? Because light attracts bugs!")

    elif user_message == "how old are you":
        print("ChatBot: I am just a program, so I don't have an age.")

    elif user_message == "what is my name":
        print("ChatBot: Your name is " + name + "!")

    elif user_message == "what time is it":
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print("ChatBot: The current time is", current_time)

    elif user_message == "what is today's date":
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("ChatBot: Today's date is", current_date)
        
    elif user_message == "bye":
        print("ChatBot: Goodbye! Have a nice day!")
        break

    elif user_message == "calculate":
        try:
            number1 = float(input("Enter first number: "))
            operator = input("Enter operator (+, -, *, /): ")
            number2 = float(input("Enter second number: "))

            if operator == "+":
                result = number1 + number2

            elif operator == "-":
                result = number1 - number2

            elif operator == "*":
                result = number1 * number2

            elif operator == "/":
                if number2 != 0:
                    result = number1 / number2
                else:
                    print("ChatBot: Cannot divide by zero!")
                    continue

            else:
                print("ChatBot: Invalid operator!")
                continue

            print("ChatBot: The result is", result)

        except ValueError:
            print("ChatBot: Please enter valid numbers.")


    elif user_message == "help":
        print("\nChatBot: Here are the things I can do:")
        print("- Greet you")
        print("- Answer basic questions")
        print("- Remember your name")
        print("- Tell jokes")
        print("- Tell current date and time")
        print("- Perform basic calculations")
        print("- End the conversation")
        
    else:
        print("ChatBot: Sorry, I don't understand that. Can you ask something else?")
