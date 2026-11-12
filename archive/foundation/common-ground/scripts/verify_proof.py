#!/usr/bin/env python3
"""
Verify Proof Script — Prove It: The Mechanical Honesty Protocol
Forces mechanical verification of claims before completion can be declared.
The output of this script must be pasted verbatim into the response.
"""

import sys
import os
import subprocess
from pathlib import Path
from datetime import datetime


ALLOWED_SHELL_COMMANDS = [
    "ls", "cat", "head", "tail", "wc", "grep", "find",
    "echo", "pwd", "stat", "file", "diff", "test",
    "dir", "type", "where", "fc"
]


def verify_file_exists(path: str) -> None:
    """Prove that a file exists."""
    p = Path(path)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"[verify_proof] file-exists: {path}")
    print(f"[verify_proof] timestamp: {timestamp}")
    
    if p.exists():
        stat = p.stat()
        print(f"[verify_proof] RESULT: EXISTS")
        print(f"[verify_proof] size: {stat.st_size} bytes")
        print(f"[verify_proof] modified: {datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')}")
        if p.is_file():
            try:
                with open(p, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = sum(1 for _ in f)
                print(f"[verify_proof] lines: {lines}")
            except Exception:
                pass
    else:
        print(f"[verify_proof] RESULT: DOES NOT EXIST")
        print("[verify_proof] PROOF FAILED - cannot claim completion")
        sys.exit(1)


def verify_cat_tail(path: str, lines: int) -> None:
    """Show the last N lines of a file as proof of content."""
    p = Path(path)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"[verify_proof] cat-tail: {path} (last {lines} lines)")
    print(f"[verify_proof] timestamp: {timestamp}")
    
    if not p.exists():
        print(f"[verify_proof] RESULT: FILE DOES NOT EXIST")
        print("[verify_proof] PROOF FAILED - cannot claim completion")
        sys.exit(1)
    
    try:
        with open(p, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.readlines()
        
        tail = content[-lines:] if len(content) >= lines else content
        print(f"[verify_proof] RESULT: FILE EXISTS, showing last {len(tail)} lines:")
        print("---")
        for line in tail:
            print(line, end='')
        print("\n---")
    except Exception as e:
        print(f"[verify_proof] RESULT: ERROR reading file: {e}")
        sys.exit(1)


def verify_shell(command: str) -> None:
    """Run a safe shell command as proof."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Safety check: only allow allowlisted commands
    cmd_parts = command.strip().split()
    if not cmd_parts:
        print("[verify_proof] ERROR: empty command")
        sys.exit(1)
    
    base_cmd = cmd_parts[0]
    if base_cmd not in ALLOWED_SHELL_COMMANDS:
        print(f"[verify_proof] ERROR: command '{base_cmd}' not in allowlist")
        print(f"[verify_proof] Allowed commands: {', '.join(ALLOWED_SHELL_COMMANDS)}")
        sys.exit(1)
    
    print(f"[verify_proof] shell: {command}")
    print(f"[verify_proof] timestamp: {timestamp}")
    
    try:
        result = subprocess.run(
            command, shell=True, capture_output=True, text=True, timeout=10
        )
        print(f"[verify_proof] exit_code: {result.returncode}")
        print("---")
        if result.stdout:
            print(result.stdout, end='')
        if result.stderr:
            print(f"STDERR: {result.stderr}", end='')
        print("---")
        
        if result.returncode != 0:
            print(f"[verify_proof] WARNING: command exited with non-zero code")
    except subprocess.TimeoutExpired:
        print("[verify_proof] ERROR: command timed out")
        sys.exit(1)
    except Exception as e:
        print(f"[verify_proof] ERROR: {e}")
        sys.exit(1)


def main():
    import argparse
    parser = argparse.ArgumentParser(
        description="Verify Proof - mechanical honesty enforcement"
    )
    
    subparsers = parser.add_subparsers(dest="command")
    
    # file-exists subcommand
    fe_parser = subparsers.add_parser("file-exists", help="Prove a file exists")
    fe_parser.add_argument("path", help="Path to verify")
    
    # cat-tail subcommand
    ct_parser = subparsers.add_parser("cat-tail", help="Show last N lines of a file")
    ct_parser.add_argument("path", help="Path to file")
    ct_parser.add_argument("lines", type=int, help="Number of lines to show")
    
    # shell subcommand
    sh_parser = subparsers.add_parser("--shell", help="Run a safe shell command")
    sh_parser.add_argument("cmd", help="Command to run (allowlisted commands only)")
    
    # Handle --shell as a flag (the skill uses --shell syntax)
    if "--shell" in sys.argv:
        idx = sys.argv.index("--shell")
        if idx + 1 < len(sys.argv):
            verify_shell(sys.argv[idx + 1])
            return
    
    args = parser.parse_args()
    
    if args.command == "file-exists":
        verify_file_exists(args.path)
    elif args.command == "cat-tail":
        verify_cat_tail(args.path, args.lines)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
