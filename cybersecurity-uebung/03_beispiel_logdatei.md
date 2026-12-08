# 📄 Beispiel-Logdatei für Modul 4

Kopiere den Inhalt des Codeblocks unten in die Datei `securecheck/data/auth.log`.

**Format jeder Zeile:**

```
DATUM UHRZEIT STATUS user=BENUTZER ip=IP-ADRESSE
```

> Die IP-Adressen stammen aus den offiziellen **Dokumentations-Bereichen**
> (`192.0.2.x`, `198.51.100.x`, `203.0.113.x`). Sie gehören niemandem und sind extra für Beispiele reserviert.

## Inhalt für `auth.log`

```
2026-12-01 08:00:12 SUCCESS user=marco ip=192.0.2.10
2026-12-01 08:15:40 SUCCESS user=anna ip=192.0.2.11
2026-12-01 09:02:01 FAILED user=admin ip=203.0.113.45
2026-12-01 09:02:03 FAILED user=admin ip=203.0.113.45
2026-12-01 09:02:05 FAILED user=root ip=203.0.113.45
2026-12-01 09:02:07 FAILED user=admin ip=203.0.113.45
2026-12-01 09:02:09 FAILED user=root ip=203.0.113.45
2026-12-01 09:02:11 FAILED user=admin ip=203.0.113.45
2026-12-01 09:02:13 FAILED user=root ip=203.0.113.45
2026-12-01 09:02:15 FAILED user=admin ip=203.0.113.45
2026-12-01 09:02:17 FAILED user=root ip=203.0.113.45
2026-12-01 09:02:19 FAILED user=admin ip=203.0.113.45
2026-12-01 09:02:21 FAILED user=root ip=203.0.113.45
2026-12-01 09:02:23 FAILED user=admin ip=203.0.113.45
2026-12-01 10:30:00 FAILED user=anna ip=192.0.2.11
2026-12-01 10:30:20 SUCCESS user=anna ip=192.0.2.11
2026-12-01 11:45:10 FAILED user=marco ip=198.51.100.7
2026-12-01 11:45:40 FAILED user=marco ip=198.51.100.7
2026-12-01 11:46:05 FAILED user=marco ip=198.51.100.7
2026-12-01 11:46:30 FAILED user=marco ip=198.51.100.7
2026-12-01 11:47:01 FAILED user=marco ip=198.51.100.7
2026-12-01 11:47:33 FAILED user=marco ip=198.51.100.7
2026-12-01 11:48:02 FAILED user=marco ip=198.51.100.7
2026-12-01 11:48:30 SUCCESS user=marco ip=198.51.100.7
2026-12-01 13:00:00 SUCCESS user=tom ip=192.0.2.12
2026-12-01 14:20:15 FAILED user=tom ip=192.0.2.12
2026-12-01 14:20:45 FAILED user=tom ip=192.0.2.12
2026-12-01 14:21:00 SUCCESS user=tom ip=192.0.2.12

2026-12-01 15:00:00 DIESE ZEILE IST KAPUTT
2026-12-01 16:10:05 SUCCESS user=marco ip=192.0.2.10
```

## 🔍 Was du finden solltest

Versuch es erst selbst! Klapp die Lösung erst danach auf.

<details>
<summary>Lösung anzeigen</summary>

- **203.0.113.45**: 12 Fehlversuche in ~22 Sekunden, Benutzer `admin` und `root`
  → klassischer **automatisierter Brute-Force-Angriff**
- **198.51.100.7**: 7 Fehlversuche, danach **erfolgreicher Login** als `marco`
  → ⚠️ **Account möglicherweise kompromittiert!** Passwort sofort ändern.
- **192.0.2.11 / 192.0.2.12**: wenige Fehlversuche, dann Erfolg → normales Vertippen
- Die leere und die kaputte Zeile darf dein Programm **nicht** zum Absturz bringen.

</details>
