# 🔐 Sicherheits- & Zugangsdaten-Management

In diesem Ordner werden Passwörter, API-Tokens, Server-Zugänge und vertrauliche Konfigurationen verwaltet.

---

## 🛑 Die 3 eisernen Sicherheitsregeln

1. **Niemals im Klartext in Logs oder Chat**:
   - Weder User noch KI schreiben echte Passwörter oder API-Keys in `Start.md`, `Log/` oder normale Chat-Protokolle.
   - Alle sensiblen Daten verbleiben ausschließlich in der lokalen Datei `Secrets_Vault.md` (oder `.env`).
2. **Git-Schutz (`.gitignore`)**:
   - Echte Zugangsdaten-Dateien (`Secrets_Vault.md`, `.env`, `*.pem`, `*.key`) sind in `.gitignore` eingetragen und werden **niemals** in ein öffentliches Git-Repository gepusht.
3. **Template-Prinzip**:
   - Nur leere Vorlagen wie [Secrets_Vault_Template.md](Secrets_Vault_Template.md) dürfen versioniert werden.

---

## 🔒 Optional: Verschlüsselung (Empfohlen bei hochsensiblen Keys)

Wenn du Zugangsdaten verschlüsselt ablegen möchtest:

### Option A: Mit OpenSSL (Kommandozeile / Terminal)
```bash
# Verschlüsseln (erstellt Secrets_Vault.enc und fragt nach einem Master-Passwort):
openssl enc -aes-256-cbc -salt -in Secrets_Vault.md -out Secrets_Vault.enc

# Entschlüsseln bei Bedarf:
openssl enc -d -aes-256-cbc -in Secrets_Vault.enc -out Secrets_Vault.md
```

### Option B: Mit 7-Zip / WinRAR (GUI / Windows)
- Datei `Secrets_Vault.md` mit 7-Zip packen -> AES-256-Passwort vergeben -> `Secrets_Vault.7z` speichern -> Original-MD löschen.

### Option C: GPG (GNU Privacy Guard)
```bash
gpg -c Secrets_Vault.md   # erzeugt Secrets_Vault.md.gpg
gpg -d Secrets_Vault.md.gpg > Secrets_Vault.md
```
