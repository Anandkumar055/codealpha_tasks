def rule_based_chatbot():
    print(" Chatbot: Hello! I am a simple rule-based AI. (Type 'bye' to exit)")
    
    # Defining user prompts and chatbot response pairs using a dictionary and if-elif structures
    while True:
        # Get input and clean it up
        user_input = input("You: ").lower().strip()

        # Rule evaluations based on instructions
        if user_input == "hello" or user_input == "hi":
            print("Chatbot: Hi!")
            
        elif user_input == "how are you":
            print(" Chatbot: I'm fine, thanks!")
            
        elif user_input == "bye":
            print(" Chatbot: Goodbye!")
            break  # Exit the loop and end the conversation
            
        # Optional fallback rules to make it feel responsive
        elif "your name" in user_input:
            print(" Chatbot: I'm the CodeAlpha Basic Chatbot.")
            
        else:
            print(" Chatbot: I'm sorry, I only understand basic greetings like 'hello', 'how are you', or 'bye'.")

if __name__ == "__main__":
    rule_based_chatbot()