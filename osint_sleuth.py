import subprocess
import argparse
import requests
import os
from urllib.parse import quote

def run_sherlock(username):
    print(f"🔍 Running Sherlock on: {username}")
    try:
        subprocess.run(["sherlock", username], check=True)
    except Exception as e:
        print(f"[!] Error running Sherlock: {e}")

def run_google_dorks(username, dorks_file):
    print(f"🌐 Running Google Dorks on: {username}")
    with open(dorks_file, "r") as file:
        dorks = file.readlines()
    
    for dork in dorks:
        query = dork.strip().replace("{username}", quote(username))
        print(f"Google Dork ➤ site:{query}")
        print(f"URL: https://www.google.com/search?q={query}\n")

def main():
    parser = argparse.ArgumentParser(description="🕵️‍♂️ OSINT Sleuth - Sherlock + Google Dorks")
    parser.add_argument("-u", "--username", required=True, help="Target username")
    parser.add_argument("-d", "--dorks", default="dorks_list.txt", help="Path to Google Dorks file")
    args = parser.parse_args()

    run_sherlock(args.username)
    run_google_dorks(args.username, args.dorks)

if __name__ == "__main__":
    main()
