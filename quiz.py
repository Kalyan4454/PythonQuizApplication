def check(ans, answers):
    correct = 0
    incorrect = 0
    for i in range(len(answers)):
        if ans[i] == answers[i]:
            print(f"{i+1}. Correct answer")
            correct += 1
        else:
            print(f"{i+1}. Incorrect answer --> Correct answer is {answers[i]}")
            incorrect += 1
    return correct, incorrect

def final(ans, answers):
    print("\n====================================")
    print("\n\t\t\t*********** Final Results **********\n")
    correct, incorrect = check(ans, answers)
    print("\n====================================")
    print("\n\t\t\t*********** Final Score **********\n")
    print(f"Correct : {correct}")
    print(f"InCorrect : {incorrect}")
    print(f"Score : {correct / 10 * 100:.1f}%")
    print("\n\t\t\t   '''Thanks for visiting...'''")
    print("\n====================================")
    print(f"\u00A9 2025 My Quiz")

def cques():
    answers = [4, 3, 4, 1, 1, 1, 2, 1, 1, 3]
    questions = [
        "Which of the following are correct file opening modes in C?",
        "Which keyword is used to declare an integer variable in C?",
        "Which function is used to print output in C?",
        "Each statement in C must end with which symbol?",
        "Which data type is used to store decimal numbers in C?",
        "Which of the following is a valid loop in C?",
        "Which header file is required for using printf() in C?",
        "Which operator is used to access the address of a variable in C?",
        "Which keyword is used for multiple branching in C?",
        "What is the entry point of a C program?"
    ]
    options = [
        ["r", "rb", "w", "All"],
        ["digit", "var","int", "number"],
        ["cout", "System.out.println", "echo","printf"],
        [";", ":", ".", ","],
        ["float", "decimal", "real", "number"],
        ["for", "repeat", "foreach", "until"],
        ["stdlib.h","stdio.h", "conio.h", "math.h"],
        ["&", "*", "%", "#"],
        ["switch", "case", "choice", "select"],
        ["start()", "init()", "main()", "begin()"]
    ]
    ans = []
    for i in range(10):
        print(f"\nQ{i+1}: {questions[i]}")
        for j, opt in enumerate(options[i]):
            print(f"{j+1}. {opt}")
        ans.append(int(input("Enter your answer: ")))
    final(ans, answers)

def pques():
    answers = [2, 3, 2, 1, 3, 1, 4, 2, 3, 1]
    questions = [
        "Which keyword is used to define a function in Python?",
        "Which of the following is used to define a block of code in Python?",
        "What is the correct file extension for Python files?",
        "Which function is used to display output in Python?",
        "Which data type is immutable in Python?",
        "Which loop is available in Python?",
        "Which keyword is used to handle exceptions in Python?",
        "How do you insert comments in Python code?",
        "Which collection is ordered and immutable in Python?",
        "What is the correct way to start the main block in Python?"
    ]
    options = [
        ["func", "def", "function", "lambda"],
        ["{}", "Indentation", "begin-end", "brackets"],
        [".pt", ".pyt", ".py", ".p"],
        ["print()", "echo()", "printf()", "display()"],
        ["list", "dict", "tuple", "set"],
        ["for", "foreach", "do-while", "until"],
        ["try", "except", "catch", "error"],
        ["// comment", "# comment", "/* comment */", "-- comment"],
        ["set", "list", "tuple", "dict"],
        ["if __name__ = main:", "if main:", "if __name__ == '__main__':", "main()"]
    ]
    ans = []
    for i in range(10):
        print(f"\nQ{i+1}: {questions[i]}")
        for j, opt in enumerate(options[i]):
            print(f"{j+1}. {opt}")
        ans.append(int(input("Enter your answer: ")))
    final(ans, answers)

def jques():
    answers = [2, 1, 1, 4, 1, 2, 3, 1, 3, 2]
    questions = [
        "Which keyword is used to inherit a class in Java?",
        "Which of the following is the entry point of a Java program?",
        "Which keyword is used to define a class in Java?",
        "Which operator is used for string concatenation in Java?",
        "Which access modifier makes members visible everywhere?",
        "Which loop is not available in Java?",
        "Which keyword is used to create an object in Java?",
        "Which method is used to print output in Java?",
        "Which keyword is used to handle exceptions in Java?",
        "Which collection class allows duplicates in Java?"
    ]
    options = [
        ["implements", "extends", "inherits", "using"],
        ["public static void main(String[] args)", "start()", "Main()", "main()"],
        ["class", "define", "struct", "cls"],
        [".", ":", ";", "+"],
        ["public", "protected", "private", "default"],
        ["for", "foreach", "do-while", "repeat-until"],
        ["make", "new", "create", "object"],
        ["System.println()", "cout<<", "System.out.println()", "print()"],
        ["try", "catch", "throw", "handle"],
        ["Set", "Map", "List", "Queue"]
    ]
    ans = []
    for i in range(10):
        print(f"\nQ{i+1}: {questions[i]}")
        for j, opt in enumerate(options[i]):
            print(f"{j+1}. {opt}")
        ans.append(int(input("Enter your answer: ")))
    final(ans, answers)

def main():
    print("\t\t\tWelcome to Online Quiz")
    print("\t\t\tTest your Knowledge in Coding")
    print("Select the Programming Language : \n 1. C \n 2. Python \n 3. Java \n 4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("\nCheck your Knowledge in C-Programming")
        cques()
    elif choice == 2:
        print("\nCheck your Knowledge in Python-Programming")
        pques()
    elif choice == 3:
        print("\nCheck your Knowledge in Java-Programming")
        jques()
    elif choice == 4:
        print("\nExiting....")
        print("\n\t\t\t'''Thanks for visiting...'''")
        print("\u00A9 2025 My Quiz")
    else:
        print("Invalid choice. Try again.")
        print("\n\t\t\t'''Thanks for visiting...'''")
        print("\u00A9 2025 My Quiz")
main()
