# 🛠️ Aufgaben: die vier Module

Jedes Modul hat **Pflicht-Anforderungen**, **Tipps** und einen **Bonus-Level**.
Es gibt absichtlich keine fertigen Lösungen. Versuch es selbst! 💪

---

## Modul 1 – Passwort-Checker 🔑

**Datei:** `securecheck/password_checker.py`

### Anforderungen

1. Erstelle eine Klasse `PasswordChecker`.
2. Der Konstruktor bekommt das Passwort: `PasswordChecker("MeinPasswort123")`.
3. Methoden:
   - `has_min_length(min_len=12)` → `True`/`False`
   - `has_upper()`, `has_lower()`, `has_digit()`, `has_special()` → `True`/`False`
   - `is_common(path)` → prüft, ob das Passwort in `data/common_passwords.txt` steht
   - `score()` → Zahl von 0 bis 100
   - `tips()` → Liste mit Verbesserungsvorschlägen
4. `__str__` gibt eine schöne Zusammenfassung aus, z. B.:
   ```
   Passwort: ************ | Score: 65/100 | Bewertung: mittel
   ```
   (Das Passwort selbst **nicht** im Klartext ausgeben!)

### Beispiel-Punktesystem (darfst du anpassen)

| Kriterium | Punkte |
|-----------|--------|
| Länge ≥ 8 | +10 |
| Länge ≥ 12 | +20 |
| Länge ≥ 16 | +10 |
| Großbuchstabe | +15 |
| Kleinbuchstabe | +15 |
| Zahl | +15 |
| Sonderzeichen | +15 |
| Steht in Liste häufiger Passwörter | **Score = 0** |

### Tipps

- `any(c.isupper() for c in passwort)` prüft, ob mindestens ein Großbuchstabe drin ist.
- `string.punctuation` enthält alle Sonderzeichen.
- Lege `data/common_passwords.txt` selbst an, z. B. mit: `123456`, `passwort`, `password`, `qwertz`, `hallo123`, `111111`, `letmein`, `admin` …

### 🎁 Bonus

- Berechne die **Entropie** (siehe `01_grundlagen.md`) mit `math.log2()`.
- Erkenne Muster wie `abc`, `123` oder Tastaturfolgen wie `qwertz`.

---

## Modul 2 – Hashing & Salt 🧂

**Datei:** `securecheck/password_vault.py`

### Anforderungen

1. Erstelle eine Klasse `PasswordVault`, die Benutzer in `data/users.json` speichert.
2. Methoden:
   - `register(username, password)`:
     - lehnt schwache Passwörter ab (nutze dein `PasswordChecker` aus Modul 1!)
     - erzeugt einen Salt
     - speichert **nur** `username`, `salt`, `hash`, **niemals das Passwort**
   - `login(username, password)` → `True`/`False`
   - `_hash(password, salt)` → private Hilfsmethode
3. Beispiel-Inhalt von `users.json`:
   ```json
   {
     "marco": {
       "salt": "a3f9c1...",
       "hash": "5e884898da..."
     }
   }
   ```

### Tipps

```python
import hashlib, secrets

salt = secrets.token_hex(16)
h = hashlib.sha256((salt + "passwort").encode()).hexdigest()
```

- `json.load()` / `json.dump()` zum Lesen/Schreiben.
- Was passiert, wenn die Datei noch nicht existiert? → `os.path.exists()` oder `try/except FileNotFoundError`.

### Selbst-Check (beantworte schriftlich)

- Warum darf man das Passwort nicht im Klartext speichern?
- Was passiert ohne Salt, wenn zwei Nutzer das gleiche Passwort haben?

### 🎁 Bonus

- Ersetze SHA-256 durch `hashlib.pbkdf2_hmac("sha256", ..., iterations=200_000)`.
- Sperre einen Benutzer nach 3 falschen Login-Versuchen.
- Nutze `secrets.compare_digest()` für den Hash-Vergleich (Schutz vor Timing-Angriffen).

---

## Modul 3 – Klassische Verschlüsselung 🏛️

**Datei:** `securecheck/ciphers.py`

### Anforderungen

1. Basisklasse `Cipher` mit den Methoden `encrypt(text)` und `decrypt(text)`
   (die in der Basisklasse nur `raise NotImplementedError` machen).
2. `CaesarCipher(Cipher)`:
   - Konstruktor bekommt `shift` (z. B. 3)
   - `"HALLO"` mit Shift 3 → `"KDOOR"`
   - Groß- und Kleinbuchstaben beibehalten, andere Zeichen unverändert lassen
3. `VigenereCipher(Cipher)`:
   - Konstruktor bekommt ein Schlüsselwort (z. B. `"KEY"`)
   - Jeder Buchstabe wird mit einem anderen Shift verschoben (je nach Buchstabe im Schlüssel)
4. Funktion `brute_force_caesar(chiffretext)`:
   - gibt alle 25 möglichen Entschlüsselungen aus
   - finde damit die Lösung von: **`Gdv lvw hlq jhkhlphu Whaw`**

### Tipps

```python
# Buchstabe verschieben:
neu = chr((ord(c) - ord('A') + shift) % 26 + ord('A'))
```

- Du kennst Vererbung schon von `ScoutBot(Robot)`. Hier ist es genauso!

### 🎁 Bonus

- **Häufigkeitsanalyse:** Zähle die Buchstaben im Chiffretext. Der häufigste ist im Deutschen meist ein „E“, damit findest du den Shift automatisch.
- Schreib in 3–4 Sätzen auf: Warum benutzt man heute AES statt Caesar?

---

## Modul 4 – Log-Analyse 🕵️

**Datei:** `securecheck/log_analyzer.py`

### Anforderungen

1. Speichere das Beispiel-Log aus `03_beispiel_logdatei.md` als `data/auth.log`.
2. Klasse `LogAnalyzer`:
   - Konstruktor bekommt den Pfad zur Log-Datei
   - `parse()` → liest jede Zeile ein und zerlegt sie in Datum, Uhrzeit, Status, Benutzer, IP
   - `failed_by_ip()` → Dictionary `{ip: anzahl_fehlversuche}`
   - `suspicious_ips(threshold=5)` → Liste der IPs mit **mehr als** `threshold` Fehlversuchen
   - `report()` → übersichtliche Ausgabe
3. Beispiel-Ausgabe:
   ```
   === Sicherheitsbericht ===
   Gültige Zeilen:         29  (1 fehlerhafte übersprungen)
   Erfolgreiche Logins:     7
   Fehlgeschlagene Logins: 22

   ⚠️ Verdächtige IPs:
     203.0.113.45  → 12 Fehlversuche (Benutzer: admin, root)
     198.51.100.7  →  7 Fehlversuche (Benutzer: marco)
   ```

### Tipps

- `zeile.split()` zerlegt die Zeile an Leerzeichen.
- `from collections import Counter` macht das Zählen sehr einfach.
- Überspringe leere Zeilen und fehlerhafte Zeilen, ohne dass das Programm abstürzt.

### Selbst-Check

- Hat eine verdächtige IP am Ende **doch** erfolgreich eingeloggt? Was würde das bedeuten?

### 🎁 Bonus

- Nutze `datetime`, um nur Fehlversuche **innerhalb von 60 Sekunden** zu zählen.
- Erkenne, ob eine IP **viele verschiedene Benutzernamen** ausprobiert (Password Spraying).
- Schreibe den Bericht zusätzlich in `data/report.txt`.

---

## 🏁 Abschluss: `main.py`

Verbinde alle Module in einem Konsolen-Menü (siehe `00_plan.md`, Phase 5).
Wenn alles läuft: **Commit + Push**. Du hast dein erstes Security-Tool gebaut! 🎉
