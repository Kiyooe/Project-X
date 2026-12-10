# 🗺️ Dein Fahrplan: so gehst du vor

Dieser Plan ist für etwa **5–7 Wochen** bei ein paar Stunden pro Woche gedacht.
Lass dir Zeit, denn Verstehen ist wichtiger als Tempo.

> 🦜 **Parallel dazu:** `05_lernpfad_parrot_os.md` ist dein großer Lernpfad mit Linux, Netzwerk und den Tools auf Parrot OS.
> SecureCheck ist dort die „Python-Spur“.

---

## ✅ Phase 0 – Vorbereitung (1–2 Tage)

- [ ] Python 3.10+ installiert? → im Terminal `python --version` prüfen
- [ ] Editor eingerichtet (z. B. VS Code mit Python-Erweiterung)
- [ ] Ordner `securecheck/` und `securecheck/data/` anlegen
- [ ] `01_grundlagen.md` komplett durchlesen
- [ ] Git-Routine üben: nach jedem fertigen Schritt **committen**
  ```bash
  git add .
  git commit -m "Modul 1: Längenprüfung hinzugefügt"
  git push
  ```

> 💡 **Tipp:** Kleine Commits mit klaren Nachrichten. So siehst du später deinen Fortschritt.

---

## ✅ Phase 1 – Modul 1: Passwort-Checker (Woche 1)

**Ziel:** Ein Passwort eingeben → Bewertung 0–100 + Verbesserungstipps.

- [ ] Klasse `PasswordChecker` anlegen (wie bei deinem `Robot`: `__init__`, `__str__`)
- [ ] Prüfung: Länge, Groß-/Kleinbuchstaben, Zahlen, Sonderzeichen
- [ ] Liste häufiger Passwörter aus Datei laden und vergleichen
- [ ] Punktesystem bauen
- [ ] Mit mindestens 10 Test-Passwörtern ausprobieren
- [ ] 🎁 Bonus: Entropie berechnen

**Python-Themen, die du hier übst:** Strings, `any()`, Dateien lesen, Methoden

---

## ✅ Phase 2 – Modul 2: Hashing & Salt (Woche 2)

**Ziel:** Benutzer registrieren und einloggen, **ohne** Passwörter im Klartext zu speichern.

- [ ] Erst ausprobieren: `hashlib.sha256("hallo".encode()).hexdigest()`
- [ ] Klasse `PasswordVault` mit `register()` und `login()`
- [ ] Salt mit `secrets.token_hex()` erzeugen
- [ ] Daten in einer JSON-Datei speichern
- [ ] Modul 1 einbinden: schwache Passwörter bei der Registrierung ablehnen
- [ ] 🎁 Bonus: auf `hashlib.pbkdf2_hmac` umsteigen

**Python-Themen:** `hashlib`, `secrets`, `json`, Dictionaries

---

## ✅ Phase 3 – Modul 3: Verschlüsselung (Woche 3)

**Ziel:** Caesar und Vigenère verstehen und Caesar selbst knacken.

- [ ] Caesar: `encrypt()` und `decrypt()`
- [ ] Caesar per Brute-Force knacken (alle 25 Schlüssel durchprobieren)
- [ ] Vigenère: `encrypt()` und `decrypt()`
- [ ] Eine kurze Notiz schreiben: *Warum ist Caesar unsicher?*
- [ ] 🎁 Bonus: Häufigkeitsanalyse (der Buchstabe „E“)

**Python-Themen:** `ord()`, `chr()`, Modulo `%`, Schleifen, Vererbung (gemeinsame Basisklasse)

---

## ✅ Phase 4 – Modul 4: Log-Analyse (Woche 4)

**Ziel:** Verdächtige IP-Adressen in einer Log-Datei finden.

- [ ] Beispiel-Log aus `03_beispiel_logdatei.md` als `data/auth.log` speichern
- [ ] Klasse `LogAnalyzer`: Datei Zeile für Zeile einlesen
- [ ] Fehlgeschlagene Logins pro IP zählen
- [ ] IPs mit mehr als 5 Fehlversuchen als verdächtig melden
- [ ] Bericht ausgeben (Konsole oder Textdatei)
- [ ] 🎁 Bonus: Zeitfenster berücksichtigen (z. B. 5 Fehlversuche in 1 Minute)

**Python-Themen:** Dateien, `split()`, `collections.Counter`, eventuell `re` (Regex), `datetime`

---

## ✅ Phase 5 – Modul 5: Port-Scanner (Woche 5)

**Ziel:** Offene Ports auf deinem **eigenen** Rechner finden und verstehen, was ein Port-Scan ist.

- [ ] `01_grundlagen.md`, Abschnitt 7 lesen (IP, Ports & TCP-Handshake)
- [ ] Klasse `PortScanner` mit Sperre: nur `127.0.0.1` / `localhost` erlaubt
- [ ] Einen einzelnen Port prüfen (`socket.connect_ex`)
- [ ] Einen Bereich von Ports scannen
- [ ] Testen mit eigenen Diensten: `python3 -m http.server 8000` und `nc -lvnp 4444`
- [ ] Ergebnis mit `nmap -sT` vergleichen
- [ ] 🎁 Bonus: Threads, Banner-Grabbing, `argparse`

**Python-Themen:** `socket`, `try`/`except`, `time`, eventuell `concurrent.futures` und `argparse`

---

## ✅ Phase 6 – Alles zusammenbauen (Woche 6)

- [ ] `main.py` mit einem Menü:
  ```
  === SecureCheck ===
  1) Passwort prüfen
  2) Benutzer registrieren / einloggen
  3) Text ver-/entschlüsseln
  4) Log-Datei analysieren
  5) Ports scannen (nur localhost)
  0) Beenden
  ```
- [ ] Fehler abfangen (`try`/`except`), z. B. wenn eine Datei fehlt
- [ ] README im Ordner `securecheck/` schreiben: Was kann das Tool, wie startet man es?

---

## ✅ Phase 7 – Wissen vertiefen (ab Woche 7)

- [ ] Weiter mit `05_lernpfad_parrot_os.md` (dort geht es ab Phase 2 mit nmap, Web-Security & Co. weiter)
- [ ] Account bei **TryHackMe** erstellen → Pfad *„Pre Security“* starten
- [ ] **OverTheWire Bandit** Level 0–10 (Linux-Grundlagen)
- [ ] Ideen aus `04_ressourcen_und_naechste_schritte.md` auswählen
- [ ] Optional: Tests mit `unittest` oder `pytest` für deine Module schreiben

---

## 🧭 Arbeitsweise-Tipps

1. **Erst verstehen, dann coden:** Lies zuerst die Grundlagen zu jedem Modul.
2. **Klein anfangen:** Erst eine Funktion, die funktioniert, dann erweitern.
3. **Viel `print()`:** Schau dir Zwischenergebnisse an.
4. **Lerntagebuch:** Schreib dir nach jedem Modul 3–5 Sätze auf, was du gelernt hast.
5. **Steckst du fest?** Erst 20 Minuten selbst probieren, dann googeln oder nachfragen.
6. **Keine fertigen Lösungen kopieren:** Der Lerneffekt entsteht beim Selbermachen.
