import sys

class Level:
    def __init__(self, name, description, puzzle_code, expected_output, hint):
        self.name = name
        self.description = description
        self.puzzle_code = puzzle_code  # The broken or incomplete code
        self.expected_output = expected_output  # What the executed code must return/print
        self.hint = hint

class Game:
    def __init__(self):
        self.player_name = ""
        self.current_level_idx = 0
        self.levels = self.setup_levels()

    def setup_levels(self):
        return [
            # LEVEL 1: BEGINNER (Syntax, Variables, Basic Data Types)
            Level(
                name="Level 1: The Gates of Syntax",
                description=(
                    "The gatekeeper demands a greeting. You must fix the code below "
                    "so it concatenates the variables and prints exactly: 'Hello, World!'"
                ),
                puzzle_code=(
                    "# Fix the bugs in this code!\n"
                    "greeting = 'Hello'\n"
                    "target = 'World'\n"
                    "# Your goal: make result equal 'Hello, World!'\n"
                    "result = greeting + target"
                ),
                expected_output="Hello, World!",
                hint="Remember to add a comma and a space between the words! e.g., greeting + ', ' + target"
            ),
            
            # LEVEL 2: INTERMEDIATE (Lists, Loops, and Functions)
            Level(
                name="Level 2: The Chamber of Loops",
                description=(
                    "A magical barrier requires a key array. Modify the function to take a list "
                    "of numbers and return a NEW list containing ONLY the even numbers."
                ),
                puzzle_code=(
                    "def filter_even_numbers(numbers):\n"
                    "    even_list = []\n"
                    "    # Write a for loop to check each number\n"
                    "    # Hint: use the modulo operator (%)\n"
                    "    \n"
                    "    return even_list\n"
                    "\n"
                    "# The system will test your function with [1, 2, 3, 4, 5, 6]\n"
                    "result = filter_even_numbers([1, 2, 3, 4, 5, 6])"
                ),
                expected_output=[2, 4, 6],
                hint="Loop through numbers: 'for num in numbers:'. If 'num % 2 == 0', append it to even_list."
            ),

            # LEVEL 3: ADVANCED (Decorators, Generators, and Magic Methods)
            Level(
                name="Level 3: The Sanctum of the Decorator",
                description=(
                    "To access the Source Code, you must master metaprogramming. "
                    "Create a decorator function named 'uppercase_decorator' that changes the output "
                    "of the wrapper function to all uppercase letters."
                ),
                puzzle_code=(
                    "def uppercase_decorator(func):\n"
                    "    def wrapper():\n"
                    "        # Call the original function, modify its result, and return it\n"
                    "        original_result = func()\n"
                    "        return original_result\n"
                    "    return wrapper\n"
                    "\n"
                    "@uppercase_decorator\n"
                    "def get_secret_pass():\n"
                    "    return 'open sesame'\n"
                    "\n"
                    "result = get_secret_pass()"
                ),
                expected_output="OPEN SESAME",
                hint="Use the string method '.upper()' on the original_result before returning it."
            )
        ]

    def start(self):
        print("=" * 60)
        print("       WELCOME TO THE PYTHON CHRONICLES: QUEST FOR THE SOURCE       ")
        print("=" * 60)
        self.player_name = input("Enter your Coder Name: ").strip() or "Anonymous"
        print(f"\nWelcome, {self.player_name}. Your journey from Novice to Grandmaster begins now...\n")
        self.play_loop()

    def play_loop(self):
        while self.current_level_idx < len(self.levels):
            level = self.levels[self.current_level_idx]
            print("\n" + "#" * 40)
            print(f"CURRENT ZONE: {level.name}")
            print("#" * 40)
            print(level.description)
            print("\n--- BASE CODE PROVIDED ---")
            print(level.puzzle_code)
            print("--------------------------")
            
            print("\nInstructions: Type or paste your corrected/completed version of the code.")
            print("Type 'HINT' for help, or 'EXIT' to quit. When done, type 'RUN' on a blank line to execute.")
            
            user_code = self.collect_user_code()
            
            if user_code == "EXIT":
                print("Exiting game. Goodbye!")
                sys.exit()
            elif user_code == "HINT":
                print(f"\n[HINT]: {level.hint}")
                continue
                
            self.evaluate_code(user_code, level)

        print("\n" + "=" * 60)
        print(f"CONGRATULATIONS, GRANDMASTER {self.player_name.upper()}!")
        print("You have successfully mastered Python from basic syntax to advanced decorators.")
        print("=" * 60)

    def collect_user_code(self):
        lines = []
        while True:
            line = input("> ")
            if line.strip() == "RUN":
                break
            if line.strip() == "EXIT":
                return "EXIT"
            if line.strip() == "HINT":
                return "HINT"
            lines.append(line)
        return "\n".join(lines)

    def evaluate_code(self, user_code, level):
        print("\nCompiling and running your code...")
        
        # Isolated environment dictionary to catch variables created by user code
        local_env = {}
        
        try:
            # Safely exec the code within local_env scope
            exec(user_code, {}, local_env)
            
            # Check if 'result' exists in the user's executed code
            if 'result' not in local_env:
                print("❌ ERROR: Your code executed, but you did not define a 'result' variable!")
                return
            
            user_result = local_env['result']
            print(f"Your 'result' output: {user_result} (Type: {type(user_result).__name__})")
            
            if user_result == level.expected_output:
                print("✅ SUCCESS! The seal is broken. You advance to the next level.")
                self.current_level_idx += 1
            else:
                print(f"❌ INCORRECT OUTPUT. Expected: {level.expected_output}")
                
        except Exception as e:
            print(f"💥 RUNTIME ERROR: {e}")
            print("Check your syntax, indentation, or logic and try again!")

if __name__ == "__main__":
    game = Game()
    game.start()