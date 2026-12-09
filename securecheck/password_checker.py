import string
import os
class PasswordChecker:

    def __init__(self, password):
        self.password = password

    def has_min_length(self, min_len=12):
        if len(self.password) >= min_len:
            return True
        else:
            return False

    def has_upper(self):
        if any(c.isupper() for c in self.password):
            return True
        else:
            return False

    def has_lower(self):
        if any(c.islower() for c in self.password):
            return True
        else:
            return False
        
    def has_digit(self):
        if any(c.isdigit() for c in self.password):
            return True 
        else:
            return False

    def has_special(self):
        if any(c in string.punctuation for c in self.password):
            return True
        else:
            return False

    def is_common(self,path = "data/common_passwords.txt"):
        with open(path, encoding="utf-8") as f:
            for zeile in f:
                if zeile.strip() == self.password:
                    return True
            return False
                

        
if __name__ == "__main__":
    pc = PasswordChecker("Hallo123!")
    print("Länge >= 12:", pc.has_min_length())   # False
    print("Länge >= 8: ", pc.has_min_length(8))  # True
    print("Groß:       ", pc.has_upper())        # True
    print("Klein:      ", pc.has_lower())        # True
    print("Ziffer:     ", pc.has_digit())        # True
    print("Sonderz.:   ", pc.has_special())      # True

    pc2 = PasswordChecker("hallo")
    print("--- hallo ---")
    print("Groß:       ", pc2.has_upper())       # False
    print("Ziffer:     ", pc2.has_digit())       # False
    print("Sonderz.:   ", pc2.has_special())     # False
        
    pfad = os.path.join(os.path.dirname(__file__), "data", "common_passwords.txt")

    print("--- is_common ---")
    print("admin:    ", PasswordChecker("admin").is_common(pfad))      # True
    print("hallo123: ", PasswordChecker("hallo123").is_common(pfad))   # True
    print("Hallo123!:", PasswordChecker("Hallo123!").is_common(pfad))  # False