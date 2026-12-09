import string
import os

STANDARD_PFAD = os.path.join(os.path.dirname(__file__), "data", "common_passwords.txt")

class PasswordChecker:

    def __init__(self, password,path=STANDARD_PFAD):
        self.password = password
        self.path = STANDARD_PFAD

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

    def is_common(self,path=STANDARD_PFAD):
        with open(path, encoding="utf-8") as f:
            for zeile in f:
                if zeile.strip() == self.password:
                    return True
            return False

    def score(self, path=STANDARD_PFAD):
        if self.is_common(path):
            return 0
        punkte = 0
        if self.has_upper():
            punkte += 15
        if self.has_lower():
            punkte += 15
        if self.has_min_length(8):
            punkte += 10
        if self.has_min_length(12):
            punkte += 20
        if self.has_min_length(16):
            punkte += 10
        if self.has_digit():
            punkte += 15
        if self.has_special():
            punkte += 15
        return punkte

    def tips(self, path=STANDARD_PFAD):
        tipps = []
        if self.is_common(path):
            tipps.append("Dieses Passwort steht in der Liste häufiger Passwörter. Wähle ein ganz anderes!")
        if not self.has_min_length(12):
            tipps.append("Mach das Passwort mindestens 12 Zeichen lang.")
        if not self.has_upper():
            tipps.append("Füge einen Großbuchstaben hinzu.")
        if not self.has_lower():
            tipps.append("Füge einen Kleinbuchstaben hinzu.")
        if not self.has_digit():
            tipps.append("Füge eine Zahl hinzu.")
        if not self.has_special():
            tipps.append("Füge ein Sonderzeichen hinzu (z. B. ! ? #).")
        return tipps

    def __str__(self,path=STANDARD_PFAD):
        sterne = "*" *len(self.password)
        s = self.score()
        if s < 30:
            Bewertung = "schwach"
        elif s < 50:
            Bewertung = "mittel"
        else:
            Bewertung = "stark"
        return f" PasswordChecker: {sterne} | Score {s}/100  | Bewertung: {Bewertung}"


        # regeln = [
        #     "min_length": 20,
        #     "upper": 10,
        #     "lower": 10,
        #     "digit": 10,
        #     "special": 10]
        # score = 0
        # for erfuellt, wert in regeln:
        #     if erfuellt:
        #         score += wert
        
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

    print("--- score ---")
    tests = {
        "admin": 0,
        "hallo": 15,
        "Hallo123!": 70,
        "Sommer2024": 55,
        "MeinPasswort123": 75,
        "abcdefghijklmnop": 55,
        "Mein-Sicheres-Passwort-2024!": 100,
    }
    for pw, erwartet in tests.items():
        ergebnis = PasswordChecker(pw).score(pfad)
        status = "OK" if ergebnis == erwartet else "FALSCH"
        print(f"{status:6} {pw:30} erwartet {erwartet:3}, bekommen {ergebnis}")
        print("--- tips ---")
    for pw in ["hallo", "admin", "Hallo123!", "Mein-Sicheres-Passwort-2024!"]:
        print(pw, "→", PasswordChecker(pw).tips(pfad))
    print("--- __str__ ---")
    for pw in ["admin", "hallo", "Hallo123!", "Mein-Sicheres-Passwort-2024!"]:
        pc = PasswordChecker(pw)
        ausgabe = str(pc)
        print(ausgabe)

        # Sicherheits-Check: das Passwort darf NICHT in der Ausgabe stehen
        if pw in ausgabe:
            print("   ⚠️ FEHLER: Passwort steht im Klartext in der Ausgabe!")