from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]


def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    result = puzzle.check_answer(user_answer)

    if result == True:
        print("Success! You solved the puzzle.")
    else:
        attempts = puzzle.get_attempts()
        remaining = 3 - attempts
        print("Incorrect answer.")
        print(f"Incorrect attempts: {attempts}")
        print(f"Remaining attempts: {remaining}")
        if puzzle.is_locked_out() == True:
            print("SECURITY WARNING: Three incorrect attempts reached! Puzzle is locked.")

    return result


def get_current_puzzle():
    for puzzle in escape_puzzles:
        if puzzle.get_status() == False:
            return puzzle
    return None


def view_progress():
    print("===== PUZZLE PROGRESS =====")
    first_unsolved_seen = False
    number = 1

    for puzzle in escape_puzzles:
        if puzzle.get_status() == True:
            status = "SOLVED"
        elif first_unsolved_seen == False:
            first_unsolved_seen = True
            if puzzle.is_locked_out() == True:
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"{number}. {puzzle.puzzle_name} - {status}")
        number = number + 1


def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    total_attempts = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts = total_attempts + attempts
        print(f"{puzzle.puzzle_name}: {attempts}")

    print("----------------------------")
    print(f"Total Incorrect Attempts: {total_attempts}")


def solve_current_puzzle():
    current_puzzle = get_current_puzzle()

    if current_puzzle == None:
        print("====================================")
        print("ESCAPE SUCCESSFUL! You have unlocked the laboratory!")
        print("====================================")
        return

    if current_puzzle.is_locked_out() == True:
        print(f"SECURITY WARNING: {current_puzzle.puzzle_name} is SECURITY LOCKED. No further attempts are allowed.")
        return

    solved_now = run_puzzle(current_puzzle)

    if solved_now == True:
        next_puzzle = get_current_puzzle()
        if next_puzzle == None:
            print("====================================")
            print("ESCAPE SUCCESSFUL! You have unlocked the laboratory!")
            print("====================================")
        else:
            print(f"Next puzzle available: {next_puzzle.puzzle_name}")
    else:
        print("Returning to main menu...")
