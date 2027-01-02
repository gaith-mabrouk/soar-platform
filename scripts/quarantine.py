ubuntu@ip-172-31-20-89:~$ sudo cat /var/ossec/active-response/bin/quarantine.py
#!/usr/bin/env python3
import sys, json, os, shutil, time

data = json.loads(sys.stdin.readline())["parameters"]["alert"]["data"]
path = os.path.realpath(data["path"])
stored = os.path.join("/var/quarantine", os.path.basename(path) + ".quar")

def log(text):
    with open("/var/ossec/logs/active-responses.log", "a") as f:
        f.write(time.strftime("%F %T") + " quarantine: " + text + "\n")

if not path.startswith("/opt/soar-watch/"):
    log("refus " + path)
    sys.exit(1)

if data["action"] == "quarantine" and os.path.isfile(path):
    shutil.move(path, stored)
    os.chmod(stored, 0o000)
    log("isole " + path)
elif data["action"] == "restore" and os.path.isfile(stored):
    os.chmod(stored, 0o644)
    shutil.move(stored, path)
    log("restaure " + path)
ubuntu@ip-172-31-20-89:~$
