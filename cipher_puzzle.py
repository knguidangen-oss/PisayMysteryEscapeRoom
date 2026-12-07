from escape_puzzle import EscapePuzzle


class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("Decode the encrypted message:")
        print("QJTBZ")
        print("HINT: Move each letter one position")
        print("backward in the alphabet.")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False
        input = str(user_answer).upper()
        if self.is_correct(input):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False


