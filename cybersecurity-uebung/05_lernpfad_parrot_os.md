# 🦜 Lernpfad: Cybersecurity mit Parrot OS

Dein Fahrplan vom Einstieg bis zur ersten Spezialisierung, gedacht für etwa **5–8 Stunden pro Woche**.
Die Wochenangaben sind nur grobe Richtwerte. Verstehen ist wichtiger als Tempo.

**Zwei Spuren laufen parallel:**

- 🐧 **Parrot-Spur**: Linux, Netzwerke und die Tools auf deinem Parrot OS
- 🐍 **Python-Spur**: dein Projekt **SecureCheck** (siehe `00_plan.md` und `02_aufgaben.md`)

> ✅ **Abhaken:** In Obsidian oder VS Code einfach auf die Checkbox klicken, oder `[ ]` durch `[x]` ersetzen.
> Danach committen, dann siehst du deinen Fortschritt auch in der Git-Historie.

> ⚠️ **Goldene Regel:** Greif nur Systeme an, die **dir gehören** oder für die du eine **schriftliche Erlaubnis** hast.
> Zum Üben gibt es dein eigenes Lab und Plattformen wie TryHackMe oder Hack The Box.
> Details: `04_ressourcen_und_naechste_schritte.md` → Ethik & Recht.

---

## 🧱 Phase 0: Lab einrichten (1 Wochenende)

🐧 **Parrot-Spur**

- [ ] System aktualisieren: `sudo apt update && sudo apt full-upgrade`
- [ ] VirtualBox (oder VMware) einrichten
- [ ] Falls Parrot selbst eine VM ist: **Snapshot** anlegen, bevor du experimentierst
- [ ] Ziel-VM **Metasploitable 2** herunterladen und importieren (absichtlich verwundbar, **nie** ins Internet hängen!)
- [ ] Netzwerk der Ziel-VM auf **Host-only** stellen, damit sie isoliert ist
- [ ] Docker installieren (`sudo apt install docker.io`) und **OWASP Juice Shop** starten:
  ```bash
  sudo docker run -d -p 3000:3000 bkimminich/juice-shop
  # danach im Browser: http://localhost:3000
  ```
- [ ] Notiz-System festlegen (z. B. Obsidian): Pro Übung notieren, **was** du gemacht hast, **welche Befehle** und **was passiert** ist

🐍 **Python-Spur**

- [x] SecureCheck Modul 1: `PasswordChecker` ✅
- [ ] Modul 1 Bonus: Entropie mit `math.log2()` berechnen

---

## 🐧 Phase 1: Linux- und Netzwerk-Grundlagen (Woche 1–4)

Das Fundament. Wer hier spart, hängt später bei jedem Tool fest.

### Linux

- [ ] **OverTheWire Bandit** Level 0–10
- [ ] **OverTheWire Bandit** Level 11–20
- [ ] Dateirechte lesen und ändern: `ls -l`, `chmod`, `chown`. Was bedeutet `rwxr-x---`?
- [ ] Prozesse: `ps aux`, `htop`, `kill`
- [ ] Suchen und Filtern: `find`, `grep`, Pipes `|`, Umleitungen `>` und `>>`
- [ ] Pakete verwalten: `apt search`, `apt install`, `apt remove`
- [ ] Ein eigenes kleines Bash-Skript schreiben und mit `chmod +x` ausführbar machen

### Netzwerk

- [ ] TCP/IP-Modell verstehen: IP, Ports, TCP vs. UDP (siehe `01_grundlagen.md`, Abschnitt 7)
- [ ] Eigene IP und Gateway anzeigen: `ip a`, `ip r`
- [ ] DNS-Abfrage: `dig example.com`
- [ ] HTTP-Request „roh“ ansehen: `curl -v http://example.com`
- [ ] **Wireshark**: Eigenen Aufruf von `http://example.com` mitschneiden und den **TCP-Handshake** (SYN → SYN-ACK → ACK) finden
- [ ] **netcat**: Mini-Chat zwischen zwei Terminals bauen
  ```bash
  nc -lvnp 4444          # Terminal 1: lauscht
  nc 127.0.0.1 4444      # Terminal 2: verbindet sich
  ```
- [ ] TryHackMe-Pfad **„Pre Security“** abschließen

🐍 **Python-Spur**

- [ ] SecureCheck Modul 2: Hashing & Salt (`PasswordVault`)
- [ ] SecureCheck Modul 3: Caesar & Vigenère (`ciphers.py`)

---

## 🔍 Phase 2: Reconnaissance und Scanning (Woche 5–7)

- [ ] **nmap** Grundlagen gegen `127.0.0.1`:
  - [ ] `nmap 127.0.0.1` (Standard-Scan)
  - [ ] `nmap -sV` (Dienste und Versionen erkennen)
  - [ ] `nmap -sC` (Standard-Skripte)
  - [ ] `nmap -p-` (alle 65535 Ports)
  - [ ] `nmap -oN scan.txt` (Ergebnis speichern)
- [ ] Deine **Metasploitable-VM** scannen und alle offenen Dienste in einer Tabelle dokumentieren
- [ ] Wireshark mitlaufen lassen, während nmap scannt: Wie sieht ein Scan „auf dem Kabel“ aus?
- [ ] **gobuster** oder **ffuf**: versteckte Pfade im Juice Shop finden (Wortlisten liegen auf Parrot meist unter `/usr/share/wordlists/`)
- [ ] Passive Infos sammeln: `whois` und `dig` für eine eigene oder eine Beispiel-Domain

🐍 **Python-Spur**

- [ ] SecureCheck Modul 4: Log-Analyse (`LogAnalyzer`)
- [ ] SecureCheck Modul 5: **Port-Scanner** (`PortScanner`), danach Ergebnisse mit nmap vergleichen!
- [ ] SecureCheck `main.py` mit Menü fertigstellen

---

## 🌐 Phase 3: Web-Security (Woche 8–13)

Für Einsteiger der dankbarste Bereich, weil man schnell Erfolge sieht.

- [ ] **OWASP Top 10** durchlesen: Was ist jeweils das Problem, und wie schützt man sich?
- [ ] **Burp Suite (Community)** einrichten:
  - [ ] Browser-Proxy einstellen (z. B. mit FoxyProxy)
  - [ ] Einen Request abfangen und verändern
  - [ ] Den **Repeater** benutzen
- [ ] **PortSwigger Web Security Academy** (kostenlos):
  - [ ] SQL-Injection: alle „Apprentice“-Labs
  - [ ] Cross-Site Scripting (XSS): alle „Apprentice“-Labs
  - [ ] Authentication: alle „Apprentice“-Labs
- [ ] **Juice Shop**: das versteckte Score-Board finden, dann alle 1-Sterne-Challenges lösen
- [ ] **sqlmap**: erst benutzen, wenn du SQL-Injection **von Hand** verstanden hast, und nur gegen dein Lab

🐍 **Python-Spur** (Ideen aus `04_ressourcen_und_naechste_schritte.md`)

- [ ] Mini-Verzeichnis-Scanner mit `requests`, nur gegen `http://localhost:3000` (dein Juice Shop)
- [ ] Phishing-Link-Checker

---

## 💥 Phase 4: Exploitation und Privilege Escalation (Woche 14–19)

Alles hier **nur gegen dein Lab** (Metasploitable) oder Übungsplattformen!

- [ ] **Metasploit** Grundlagen: `msfconsole`, `search`, `use`, `set RHOSTS`, `run`
- [ ] Einen Dienst auf Metasploitable mit Metasploit ausnutzen und verstehen, **warum** das klappt
- [ ] **searchsploit**: zu einer Dienst-Version aus deinem nmap-Scan passende Exploits finden
- [ ] **Reverse Shell** verstehen: Wer verbindet sich zu wem, und warum?
- [ ] Linux-Rechteausweitung:
  - [ ] `sudo -l` und SUID-Dateien verstehen
  - [ ] **GTFOBins** kennenlernen
  - [ ] **linPEAS** im Lab ausführen und die Ausgabe lesen lernen
- [ ] Passwörter knacken, **mit deinen eigenen Hashes** aus SecureCheck Modul 2:
  - [ ] **John the Ripper** gegen deine SHA-256-Hashes
  - [ ] **hashcat**: passenden Modus finden (`hashcat --help | grep -i sha256`)
  - [ ] Vergleich: Wie viel länger dauert es bei PBKDF2? Notiere, warum langsame Hashes schützen.
- [ ] **Red trifft Blue:** Mit `hydra` einen SSH-Login auf Metasploitable angreifen, danach dort `/var/log/auth.log` ansehen. Würde dein `LogAnalyzer` den Angriff erkennen?
- [ ] TryHackMe-Pfad **„Jr Penetration Tester“** starten
- [ ] Hack The Box **„Starting Point“** Tier 0

🐍 **Python-Spur**

- [ ] Eigener Hash-Cracker mit Wortliste (`hashlib`) gegen deine `users.json`
- [ ] `LogAnalyzer` so erweitern, dass er das **echte** `auth.log`-Format von Linux lesen kann

---

## 🎯 Phase 5: Spezialisieren (ab Woche 20)

- [ ] Richtung wählen (siehe Karrierewege in `04_ressourcen_und_naechste_schritte.md`)
- [ ] Erstes echtes CTF mitmachen (z. B. **picoCTF**)

**🔴 Red Team / Pentest**

- [ ] Active Directory-Grundlagen (passt zu deinem Windows- und Deployment-Hintergrund!)
- [ ] TryHackMe-Raum „Active Directory Basics“
- [ ] Ziel-Zertifikat: **eJPT**

**🔵 Blue Team / SOC**

- [ ] TryHackMe-Pfad **„SOC Level 1“**
- [ ] Eigenes Mini-SIEM-Lab mit **Wazuh**
- [ ] Ziel-Zertifikat: **CompTIA Security+**

**🔎 Forensik**

- [ ] **Autopsy** (Festplatten-Forensik) ausprobieren
- [ ] **Volatility** (Arbeitsspeicher-Forensik) ausprobieren

---

## 🧰 Deine Top-10-Tools: „Kann ich sicher bedienen“

Parrot bringt Hunderte Tools mit. **Lern nicht alle**, sondern diese gut:

- [ ] `nmap`: Ports und Dienste scannen
- [ ] `Wireshark`: Netzwerkverkehr mitschneiden und lesen
- [ ] `netcat (nc)`: das „Schweizer Taschenmesser“ für Verbindungen
- [ ] `curl`: HTTP-Requests von der Kommandozeile
- [ ] `Burp Suite`: Web-Requests abfangen und manipulieren
- [ ] `gobuster` / `ffuf`: versteckte Verzeichnisse finden
- [ ] `John the Ripper` / `hashcat`: Passwort-Hashes knacken
- [ ] `Metasploit`: Exploits ausführen (nur im Lab!)
- [ ] `sqlmap`: SQL-Injection automatisieren
- [ ] `CyberChef` (im Browser): Kodieren, Dekodieren, Umwandeln

---

## 📓 Lerntagebuch-Vorlage

Nach jeder Phase 3–5 Sätze in deine Notizen:

```
## Phase X – Datum
- Das habe ich gelernt:
- Das war schwer:
- Dieses Tool/diesen Befehl merke ich mir:
- Nächster Schritt:
```
