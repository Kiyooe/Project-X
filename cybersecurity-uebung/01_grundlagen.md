# 📚 Grundlagen: die wichtigsten Begriffe einfach erklärt

## 1. Die CIA-Triade: die drei Ziele der IT-Sicherheit

| Ziel | Bedeutung | Beispiel |
|------|-----------|----------|
| **C**onfidentiality (Vertraulichkeit) | Nur Berechtigte dürfen Daten sehen | Passwörter werden nicht im Klartext gespeichert |
| **I**ntegrity (Integrität) | Daten dürfen nicht unbemerkt verändert werden | Prüfsumme (Hash) einer Datei vergleichen |
| **A**vailability (Verfügbarkeit) | Systeme müssen erreichbar sein | Server fällt nicht durch Überlastung aus |

Fast jede Sicherheitsmaßnahme schützt mindestens eines dieser drei Ziele.

---

## 2. Passwörter & Entropie

- Ein Passwort ist sicher, wenn es **schwer zu erraten** ist.
- **Länge schlägt Komplexität:** `Sonne-Tisch-Fahrrad-Blau` ist stärker als `P@ss1!`.
- **Entropie** misst, wie „zufällig“ ein Passwort ist (in Bit):

  ```
  Entropie = Länge × log2(Größe des Zeichenvorrats)
  ```

  Beispiel: 8 Zeichen, nur Kleinbuchstaben (26) → 8 × log2(26) ≈ **37,6 Bit** (schwach)
  Beispiel: 16 Zeichen, alle Zeichenarten (~94) → 16 × log2(94) ≈ **104,9 Bit** (stark)

- **Wörterbuch-Angriff:** Angreifer probieren zuerst bekannte Passwörter (`123456`, `passwort`, `qwertz` …).

---

## 3. Hashing vs. Verschlüsselung

| | Hashing | Verschlüsselung |
|-|---------|-----------------|
| Umkehrbar? | ❌ Nein (Einwegfunktion) | ✅ Ja, mit dem Schlüssel |
| Wofür? | Passwörter speichern, Integrität prüfen | Daten geheim übertragen/speichern |
| Beispiele | SHA-256, bcrypt, PBKDF2 | AES, RSA |

**Hash-Funktion:** Aus beliebigem Input wird ein Wert fester Länge.
Gleicher Input ergibt immer den gleichen Hash. Schon eine winzige Änderung ergibt einen komplett anderen Hash.

```
sha256("hallo")  → d3751d33f9cd5049c4af2b462735457e4d3baf130bcbb87f389e349fbaeb20b9
sha256("Hallo")  → 753692ec36adb4c794c973945eb2a99c1649703ea6f76bf259abb4fb838e013e
```

---

## 4. Salt

**Problem:** Zwei Nutzer mit dem Passwort `sommer2024` haben den **gleichen Hash**.
Angreifer haben riesige vorberechnete Tabellen (**Rainbow Tables**) mit Hashes bekannter Passwörter.

**Lösung:** Vor dem Hashen wird ein **zufälliger Wert (Salt)** angehängt:

```
hash = sha256(salt + passwort)
```

- Jeder Nutzer bekommt seinen eigenen Salt.
- Der Salt wird **neben dem Hash gespeichert** (er ist nicht geheim).
- Rainbow Tables werden dadurch nutzlos.

> 💡 In echten Anwendungen nutzt man **langsame** Hash-Verfahren wie `bcrypt`, `scrypt`, `Argon2` oder `PBKDF2`.
> SHA-256 ist zu schnell, Angreifer können damit Milliarden Versuche pro Sekunde machen.

---

## 5. Brute-Force

**Alle Möglichkeiten durchprobieren**, bis die richtige gefunden ist.

- Bei Caesar gibt es nur 25 Schlüssel, das ist in Millisekunden geknackt.
- Bei Logins wird sehr oft hintereinander probiert, und genau das sieht man in Log-Dateien.
- **Gegenmaßnahmen:** lange Passwörter, Sperre nach X Fehlversuchen, 2-Faktor-Authentifizierung (2FA).

---

## 6. Logs & Angriffserkennung

- **Logs** sind Protokolle, die Systeme schreiben (z. B. jeder Login-Versuch).
- **SOC** (Security Operations Center) = Team, das Logs überwacht und Angriffe erkennt.
- **Blue Team** = Verteidiger, **Red Team** = (erlaubte) Angreifer, die Schwachstellen testen.
- Typisches Warnsignal: **viele fehlgeschlagene Logins von derselben IP in kurzer Zeit**.

---

## 7. Netzwerk: IP, Ports & TCP-Handshake

- Die **IP-Adresse** ist wie die Hausnummer eines Rechners, ein **Port** wie eine Wohnungstür dahinter (0–65535).
- Hinter jeder offenen Tür wartet ein **Dienst** (Webserver, SSH, …).
- **`127.0.0.1` / `localhost`** ist immer dein eigener Rechner. Perfekt zum gefahrlosen Üben.

| Port | Dienst | Wofür |
|------|--------|-------|
| 21 | FTP | Dateiübertragung (unverschlüsselt!) |
| 22 | SSH | Verschlüsselter Fernzugriff auf die Kommandozeile |
| 53 | DNS | Namen in IP-Adressen übersetzen |
| 80 | HTTP | Webseiten (unverschlüsselt) |
| 443 | HTTPS | Webseiten (verschlüsselt) |
| 445 | SMB | Windows-Dateifreigaben |
| 3389 | RDP | Windows-Remotedesktop |

**TCP-Handshake:** So baut TCP eine Verbindung auf:

```
Du  ── SYN ──────▶  Server     „Hallo, darf ich?“
Du  ◀── SYN-ACK ──  Server     „Ja, Port ist offen!“
Du  ── ACK ──────▶  Server     „Super, los geht's.“

Ist der Port geschlossen, antwortet der Server stattdessen mit RST („Hier ist niemand“).
```

**Port-Scan:** An viele Türen klopfen und schauen, wo jemand antwortet.
Angreifer machen das, um Ziele zu finden, Verteidiger, um **eigene** offene Türen zu entdecken und zu schließen.
Scanne deshalb nur eigene Systeme oder solche, für die du eine Erlaubnis hast.

---

## 8. Mini-Glossar

| Begriff | Kurz erklärt |
|---------|--------------|
| Klartext | Unverschlüsselte, lesbare Daten |
| Chiffretext | Verschlüsselte Daten |
| Schlüssel | Geheimer Wert zum Ver-/Entschlüsseln |
| Schwachstelle | Fehler, den ein Angreifer ausnutzen kann |
| Exploit | Code/Methode, die eine Schwachstelle ausnutzt |
| 2FA | Zweiter Faktor neben dem Passwort (z. B. App-Code) |
| Phishing | Gefälschte Nachrichten, um Zugangsdaten zu stehlen |
| CTF | „Capture the Flag“, legale Hacking-Wettbewerbe zum Üben |
