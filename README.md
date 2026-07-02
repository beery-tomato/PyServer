# PyServer

PyServer is a lightweight, open‑source Ubuntu addon that automatically launches one or more Python‑based HTTP servers using a simple YAML configuration file. It’s designed for small deployments, testing environments, internal tools, and quick static‑file hosting without the overhead of full web frameworks.

---

## ✨ Features

- Automated startup of multiple HTTP servers  
- Simple YAML configuration (`servers.yaml`)  
- Runs on boot via `systemd`  
- Zero dependencies beyond Python + PyYAML  
- Minimal, readable code suitable for extension  

---

## 📦 Installation

### 1. Install dependencies

```bash
sudo apt update
sudo apt install -y python3 python3-pip
pip3 install pyyaml
```

### 2. Install PyServer

```bash
sudo mkdir -p /usr/local/bin /etc/pyserver
sudo cp pyserver.py /usr/local/bin/pyserver.py
sudo chmod +x /usr/local/bin/pyserver.py

sudo cp servers.yaml /etc/pyserver/servers.yaml
```

---

## ⚙️ Configuration

PyServer reads its configuration from:

```
/etc/pyserver/servers.yaml
```

Example:

```yaml
servers:
  - directory: /var/www/site1
    port: 8000

  - directory: /var/www/site2
    port: 8001
```

Each entry defines a directory to serve and the port to bind.

---

## 🚀 Running as a Service

Create the systemd unit:

```ini
[Unit]
Description=PyServer - automated Python HTTP servers
After=network.target

[Service]
Type=simple
User=www-data
Group=www-data
Environment=PYSERVER_CONFIG=/etc/pyserver/servers.yaml
ExecStart=/usr/bin/python3 /usr/local/bin/pyserver.py
Restart=always
RestartSec=5
WorkingDirectory=/usr/local/bin

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable pyserver
sudo systemctl start pyserver
sudo systemctl status pyserver
```

---

## 🧠 How It Works

PyServer loads your YAML config, then launches a thread for each HTTP server using Python’s built‑in `http.server` module. Each directory becomes a static web root served on its assigned port.





---

## 📁 Project Structure

```
pyserver/
├─ pyserver.py
├─ servers.yaml
└─ README.md
```

---

## 📝 License

MIT License — free to use, modify, and distribute.
