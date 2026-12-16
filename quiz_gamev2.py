#=================================
# Quiz game version 2.0
# language: Python
#==================================
import sys

questions = [
    {
      "question":"what's the correct extension for python files?",
      "options":[".py",".python",".pyt",".pt"],
        "answer":".py"
    },
    {
      "question":"what is the correct syntax to output 'Hello World' in python?",
      "options":["echo('Hello World')","print('Hello World')","p('Hello World')","printf('Hello World')"],
        "answer":"print('Hello World')"
    },
    {
      "question":"How do you insert COMMENTS in python code?",
      "options":["//This is a comment","/*This is a comment*/","#This is a comment","<!--This is a comment-->"],
        "answer":"#This is a comment"
    },
    {
      "question":"Which one is NOT a legal variable name?",
      "options":["my-var","my_var","_myvar","myvar"],
        "answer":"my-var"
    },
    {
      "question":"What is the correct file mode for reading in binary?",
      "options":["rb","wb","r","ab"],
        "answer":"rb"
    }
]

# Ctrl-D (end of input) makes input() raise EOFError,
# so we catch it and close the program nicely instead of crashing
def get_input(prompt):
    try:
        return input(prompt)
    except EOFError:
        print("\nGoodbye!")
        sys.exit()

while True:
  print("=====================Welcome to the Quiz Game!========================")
  print("1. Start Quiz")
  print("2. Exit")

  choice = get_input("Enter your choice (1 or 2): ")
  if choice == "1":
        score = 0
        # becomes True when the player types "exit" during the quiz
        quit_game = False
        for i in range(len(questions)):
            # show only the question and its options, not the answer
            print(f"Question {i + 1}: {questions[i]['question']}")
            for option in questions[i]["options"]:
                print(f"  - {option}")
            user_answer = get_input("Your answer: ").strip().lower()
            # the correct answer is stored inside each question's dictionary
            correct_answer = questions[i]["answer"]
            if user_answer == "exit":
                print("Exiting the game. Goodbye!")
                quit_game = True
                break

            # .lower() so that capital letters don't make a right answer wrong
            elif user_answer == correct_answer.lower():
                print("Correct!\n")
                score += 1

            else:
                print(f"Incorrect! The correct answer is: {correct_answer}\n")
                
        # leave the whole game, not just the questions
        if quit_game:
            break

        print(f"Your final score is: {score}/{len(questions)}\n")

  elif choice == "2":
        print("Goodbye!")
        break

  else:
        print("Invalid choice. Please enter 1 or 2.\n")
