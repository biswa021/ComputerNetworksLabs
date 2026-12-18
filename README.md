# Computer Networks Lab – Experiments 1 to 3

A ready-to-open VS Code project containing the first four Computer Networks Lab experiments.

## Open in VS Code
1. Download and extract this ZIP.
2. Open VS Code.
3. Select **File → Open Folder**.
4. Choose the extracted `Computer-Networks-Lab-Experiments-1-to-4` folder.
5. If VS Code recommends the Python extension, install it.
6. Select your Python interpreter using `Ctrl+Shift+P` → **Python: Select Interpreter**.

## Requirements
- Python 3.8 or newer
- VS Code with the Microsoft Python extension
- Git (only needed to upload the project to GitHub)
- No third-party Python packages are required.

## Project contents
- `01-network-hardware-troubleshooting/` – Windows networking commands and practical instructions.
- `02-dns-client-server/` – DNS lookup client and TCP server.
- `03-udp-client-server/` – UDP message client and server.
- `04-tcp-file-transfer/` – TCP file-transfer client and server.
- `.vscode/` – VS Code extension recommendations.
- `.gitignore` – files Git should not upload.
- `requirements.txt` – confirms no external packages are needed.

## Run the experiments

Open **Terminal → New Terminal** in VS Code. Run the server in one terminal and the client in a second terminal.

### Experiment 1
Open `01-network-hardware-troubleshooting/README.md` and follow its Windows CMD instructions. No Python script is needed.

### Experiment 2 – DNS over TCP
Terminal 1:
```bash
cd 02-dns-client-server
python dns_server.py
```
Terminal 2 (open a second terminal):
```bash
cd 02-dns-client-server
python dns_client.py
```
Enter a domain such as `www.google.com`.

### Experiment 3 – UDP messaging
Terminal 1:
```bash
cd 03-udp-client-server
python udp_server.py
```
Terminal 2:
```bash
cd 03-udp-client-server
python udp_client.py
```
Enter messages; type `exit` in the client to stop it.


## Upload to GitHub
Create a new empty GitHub repository. In the VS Code terminal, make sure the current directory is this project folder, then run:
```bash
git init
git add .
git commit -m "Add Computer Networks Lab Experiments 1-4"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Computer-Networks-Lab.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username and use the repository URL shown by GitHub.

## Notes
- Start each server before its matching client.
- Keep the server terminal open while the client runs.
- `127.0.0.1` means the same computer.
- DNS answers may vary by network and time.
- Only transfer files you own or have permission to share.
- Run the programs and capture your own actual output screenshots for your college record; sample screenshots are not fabricated or included.
