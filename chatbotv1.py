import random
import json

# Dictionary containing phrases the client can enter and corresponding responses
response = {
    "hi": ["Hello!", "مرحبا بك"],
    "hello": ["Hi!"],
    "salut": ["Salut!"],
    "أهلا": ["مرحبا بك! ماذا تريد؟"],
    "cc": ["Salut"],

    "thank you": ["Welcome!"],
    "merci": ["Bienvenue!"],
    "شكرا": ["!مرحبا بك"],

    "i want a loan": ["Okay, please fill out this form! https://www.endatamweel.tn/demandedecredit/index.php"],
    "je veux un prêt": ["D'accord, veuillez remplir ce formulaire ! https://www.endatamweel.tn/demandedecredit/index.php"],
    "نحب على قرض": ["حسنًا، من فضلك قم بملء هذا النموذج! https://www.endatamweel.tn/demandedecredit/index.php"],

    "give me the credit application": ["https://www.endatamweel.tn/demandedecredit/index.php"],
    "donner moi la demande de credit": ["https://www.endatamweel.tn/demandedecredit/index.php"],
    "أعطني الدموند": ["https://www.endatamweel.tn/demandedecredit/index.php"],

    "how many monthly payments can I pay": ["Not exceeding 5 years!"],
    "combien de mensualités puis-je payer ": ["Ne dépassant pas 5 ans!"],
    "على قداه من مرة نجم نخلص؟": ["لا تتجاوز 5 سنوات"],

    "ena intriti 3ndi lha9 fi 9ardh wale":["ifief"],
    

    "how can i pay": [
        "You can pay with this application https://play.google.com/store/apps/details?id=com.endacash.endatao&hl=fr&pli=1 or call the green number 80100349"
    ],
    "comment je peux payer": [
        "Tu peux payer avec cette application https://play.google.com/store/apps/details?id=com.endacash.endatao&hl=fr&pli=1 ou bien appeler le numero vert 80100349"
    ],
    "kifeh najem n5ales": [
        "Tnajem t5ales bel application hedhi https://play.google.com/store/apps/details?id=com.endacash.endatao&hl=fr&pli=1 wala totlob el ra9m al a5ther 80100349"
    ],
    "كيفاه نجم نخلص": [
        "اتصل بنا على رقم الأخضر 80100349 تستطيع ان تدفع عبر هده الابلكايشن https://play.google.com/store/apps/details?id=com.endacash.endatao&hl=fr&pli=1"
    ],
    "which location is the nearest to me": [
        "You can contact your nearest branch via https://www.endatamweel.tn/reseau-agences/#1608887193065-ba0e836e-0ff6"
    ],
    "quelle localisation est le plus proche de moi": [
        "Vous pouvez contacter votre agence la plus proche via https://www.endatamweel.tn/reseau-agences/#1608887193065-ba0e836e-0ff6"
    ],
    "أناهي أقرب بلاصة ليا": [
        "https://www.endatamweel.tn/reseau-agences/#1608887193065-ba0e836e-0ff6 تستطيع الإتصال بأقرب فرع لك عبر "
    ],
    "enehi a9reb blasa lia": [
        "Vous pouvez contacter votre agence la plus proche via https://www.endatamweel.tn/reseau-agences/#1608887193065-ba0e836e-0ff6"
    ],


    "i have answered the form": ["Good job!"],
    "j'ai rempli le formulaire": ["Bien fait!"],
    "هاني عمرت": ["!حسنت الفعل!"],
    "default": ["Sorry, I didn't understand that.", "J'ai pas compris", "لم افهم"],
}

# Function to handle chatbot responses
def chatbot_response(user_input):
    # Clean up the user input
    user_input = user_input.strip().lower()
    
    # If input matches predefined responses, return random response
    if user_input in response:
        return random.choice(response[user_input])
    
    # If input doesn't match any predefined responses, return default
    return random.choice(response["default"])



# Function to send welcome message
def send_welcome_message():
    welcome_message = "Welcome this is Enda Tamweel How can I assist you?"
    print("Chatbot:", welcome_message)

# Main function to start the chat
def start_chat():
    # Send welcome message before user interaction
    send_welcome_message()
    while True:
        user_input = input("You: ")

        if user_input.lower() == "bye":
            print("Chatbot: Goodbye!")
            user_input = "bye"
            break
        else:
            # Pass user input directly to the chatbot_response function
            response = chatbot_response(user_input)
            print("Chatbot:", response)

# Start the chat
if __name__ == "__main__":
    start_chat()


# Main function to start the chat
#def start_chat():
    #print("Hello! This is Enda Tamweel. You can ask for a loan, please say 'I have answered the form' to end the conversation.")
    
   # while True:
        #user_input = input("You: ")

        #if user_input.lower() == "bye":
            #print("Chatbot: Goodbye!")
            #sentence = "bye"
            #break
        #else:
           # print("Chatbot:", chatbot_response(user_input))
            #resp = chatbot_response(sentence)
            #print(resp)




# Run the chatbot
#if __name__ == "__main__":
    #start_chat()



    




   

