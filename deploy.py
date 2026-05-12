#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Deploy script for GitHub Pages
"""

import os
import sys
import subprocess
import json

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_NAME = "report-requirement-platform"

def run(cmd, cwd=None):
    result = subprocess.run(
        cmd, shell=True, cwd=cwd,
        capture_output=True, text=True,
        encoding='utf-8', errors='replace'
    )
    out = (result.stdout or "").strip()
    err = (result.stderr or "").strip()
    return out + err, result.returncode

def main():
    print("\n" + "=" * 60)
    print("  Deploy to GitHub Pages")
    print("=" * 60)

    # Step 1: Check git
    print("\n  [1/6] Checking git...")
    out, rc = run("git --version")
    if rc != 0:
        print("  ERROR: git not found")
        sys.exit(1)
    print(f"  OK: {out}")

    # Step 2: Init git repo
    print("\n  [2/6] Initializing git repo...")
    run("git init", PROJECT_DIR)
    run("git checkout -b main", PROJECT_DIR)
    print("  Done")

    # Step 3: Commit files
    print("\n  [3/6] Committing files...")
    run("git add -A", PROJECT_DIR)
    run('git commit -m "initial commit"', PROJECT_DIR)
    print("  Done")

    # Step 4: Get credentials
    print("\n  [4/6] Creating remote repository...")
    print("  Your GitHub username: ", end="", flush=True)
    username = input().strip()
    print("  Your GitHub Personal Access Token: ", end="", flush=True)
    token = input().strip()

    auth = f"{username}:{token}"

    # Create repo
    cmd = f'curl -s -u "{auth}" -X POST https://api.github.com/user/repos -H "Accept: application/vnd.github+json" -d {{"name":"{REPO_NAME}"}}'
    out, _ = run(cmd)

    if "already exists" in out.lower():
        print(f"  Repo already exists: {REPO_NAME}")
    else:
        print(f"  Repo created: {REPO_NAME}")

    # Add remote
    remote_url = f"https://{auth}@github.com/{username}/{REPO_NAME}.git"
    run(f"git remote add origin {remote_url}", PROJECT_DIR)

    # Step 5: Push
    print("\n  [5/6] Pushing to GitHub...")
    out, rc = run("git push -u origin main --force", PROJECT_DIR)
    if rc == 0:
        print("  Push successful")
    else:
        print(f"  Push result: {out}")

    # Step 6: Enable Pages
    print("\n  [6/6] Enabling GitHub Pages...")
    cmd = f'curl -s -X POST -u "{auth}" -H "Accept: application/vnd.github+json" https://api.github.com/repos/{username}/{REPO_NAME}/pages -d {{"source":{{"branch":"main","path":"/"}}}}'
    out, _ = run(cmd)

    site_url = f"https://{username}.github.io/{REPO_NAME}/"

    print("\n" + "=" * 60)
    print(f"  Your site: {site_url}")
    print("=" * 60)
    print("\n  Note: First deployment takes 1-2 minutes to go live.")
    print(f"  If the site is not accessible yet, please wait and retry.")
    print(f"\n  Manual Pages setup (if needed):")
    print(f"    1. Go to https://github.com/{username}/{REPO_NAME}")
    print(f"    2. Settings > Pages > Source: main branch > Save")

if __name__ == "__main__":
    main()
