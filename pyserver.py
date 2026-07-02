#!/usr/bin/env python3
import http.server
import socketserver
import threading
import yaml
import os
import sys

CONFIG_PATH = os.environ.get("PYSERVER_CONFIG", "/etc/pyserver/servers.yaml")


def load_config(path: str):
    if not os.path.exists(path):
        print(f"[PyServer] Config file not found: {path}")
        sys.exit(1)
    with open(path, "r") as f:
        return yaml.safe_load(f) or {}


def run_http_server(directory: str, port: int):
    os.chdir(directory)
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"[PyServer] Serving {directory} on port {port}")
        httpd.serve_forever()


def main():
    cfg = load_config(CONFIG_PATH)
    servers = cfg.get("servers", [])

    if not servers:
        print("[PyServer] No servers defined in config.")
        sys.exit(1)

    threads = []
    for srv in servers:
        directory = srv.get("directory")
        port = int(srv.get("port", 8000))

        if not directory or not os.path.isdir(directory):
            print(f"[PyServer] Invalid directory: {directory}")
            continue

        t = threading.Thread(target=run_http_server, args=(directory, port), daemon=True)
        t.start()
        threads.append(t)

    print(f"[PyServer] Started {len(threads)} HTTP server(s).")

    # Keep main thread alive
    try:
        while True:
            for t in threads:
                if not t.is_alive():
                    print("[PyServer] A server thread died.")
            # simple sleep to avoid busy loop
            import time
            time.sleep(5)
    except KeyboardInterrupt:
        print("[PyServer] Shutting down.")


if __name__ == "__main__":
    main()
