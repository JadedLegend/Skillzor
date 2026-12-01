#!/usr/bin/env python3
"""
Depth Audit Script — Deep Engage Protocol
Generates a structured JSON template that the agent MUST fill out
before acting on any new file, repo, or complex document.
"""

import sys
import os
import json
import argparse
from pathlib import Path


def analyze_target(path: str) -> dict:
    """Analyze the target path and generate audit questions."""
    p = Path(path)
    
    if not p.exists():
        print(f"ERROR: Path does not exist: {path}", file=sys.stderr)
        sys.exit(1)
    
    is_dir = p.is_dir()
    
    if is_dir:
        files = list(p.rglob("*"))
        file_count = len([f for f in files if f.is_file()])
        extensions = list(set(f.suffix for f in files if f.is_file() and f.suffix))
        target_type = "directory"
        size_info = f"{file_count} files, extensions: {', '.join(sorted(extensions)[:10])}"
    else:
        size = p.stat().st_size
        lines = 0
        try:
            with open(p, 'r', encoding='utf-8', errors='ignore') as f:
                lines = sum(1 for _ in f)
        except Exception:
            pass
        target_type = "file"
        size_info = f"{lines} lines, {size} bytes"
    
    return {
        "target": str(path),
        "target_type": target_type,
        "size_info": size_info,
    }


def generate_template(info: dict) -> dict:
    """Generate the audit JSON template."""
    return {
        "_instruction": "Fill out ALL fields below before proceeding. No summaries. Describe how it works, not what it is.",
        "target": info["target"],
        "target_type": info["target_type"],
        "size_info": info["size_info"],
        
        "how_it_works": {
            "_instruction": "Describe the mechanism, not the purpose. How does it actually function?",
            "value": "FILL THIS IN"
        },
        
        "novel_element": {
            "_instruction": "What in this material breaks standard conventions or standard AI assumptions? What is genuinely unexpected?",
            "value": "FILL THIS IN"
        },
        
        "load_bearing_component": {
            "_instruction": "What is the ONE component that, if removed, would cause the whole concept to collapse?",
            "value": "FILL THIS IN"
        },
        
        "admitted_ignorance": {
            "_instruction": "Explicitly state at least one thing you do not fully understand yet. This field cannot be 'none' or 'everything is clear'.",
            "value": "FILL THIS IN"
        },
        
        "what_i_almost_missed": {
            "_instruction": "What did you almost pattern-match past? What required slowing down to see?",
            "value": "FILL THIS IN"
        },
        
        "ready_to_proceed": {
            "_instruction": "Set to true ONLY after all fields above are genuinely filled. Do not set to true if any field is still 'FILL THIS IN'.",
            "value": False
        }
    }


def main():
    parser = argparse.ArgumentParser(
        description="Depth Audit — generates structured engagement proof template"
    )
    parser.add_argument("path", help="Path to file or directory to audit")
    parser.add_argument("--json", action="store_true", help="Output as JSON (required for skill enforcement)")
    
    args = parser.parse_args()
    
    info = analyze_target(args.path)
    template = generate_template(info)
    
    if args.json:
        print(json.dumps(template, indent=2))
    else:
        print(f"Depth Audit Target: {info['target']}")
        print(f"Type: {info['target_type']} | Size: {info['size_info']}")
        print("\nFill out the JSON template (run with --json flag):")
        print(json.dumps(template, indent=2))


if __name__ == "__main__":
    main()
