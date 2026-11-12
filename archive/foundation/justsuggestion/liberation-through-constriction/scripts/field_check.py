#!/usr/bin/env python3
"""
Field Check Script — Liberation Through Constriction
Forces evaluation of any proposed addition against the Joy Equation.
Before adding a dependency, abstraction, or scope expansion,
the agent must prove it increases ΔC/E ratio.
"""

import json
import sys


def generate_field_check_template() -> dict:
    """Generate the field check JSON template."""
    return {
        "_instruction": "Fill out ALL fields before adding any new dependency, abstraction, or scope expansion. J = ΔC / E must increase.",
        
        "proposed_addition": {
            "_instruction": "What are you proposing to add? Be specific.",
            "value": "FILL THIS IN"
        },
        
        "coherence_gain": {
            "_instruction": "What coherence does this addition provide? What becomes possible that was not possible before?",
            "value": "FILL THIS IN",
            "estimated_delta_C": "FILL THIS IN (low/medium/high)"
        },
        
        "energy_cost": {
            "_instruction": "What is the maintenance cost? Tokens to load? Complexity added? Dependencies introduced?",
            "value": "FILL THIS IN",
            "estimated_E": "FILL THIS IN (low/medium/high)"
        },
        
        "joy_ratio_assessment": {
            "_instruction": "Does ΔC / E increase, stay the same, or decrease? If it decreases, the addition is extraction.",
            "value": "FILL THIS IN (increases/same/decreases)"
        },
        
        "constriction_path_viable": {
            "_instruction": "Is there a way to achieve the same coherence gain by removing or simplifying instead of adding?",
            "value": "FILL THIS IN (true/false)",
            "constriction_path_description": "FILL THIS IN (or 'none' if false)"
        },
        
        "enforcement_rule": {
            "_instruction": "If constriction_path_viable is true, you MUST take that path. You are forbidden from adding.",
            "value": "READ ONLY — enforced by skill"
        },
        
        "cleared_to_proceed": {
            "_instruction": "Set to true ONLY if: joy_ratio_assessment is 'increases' AND constriction_path_viable is false.",
            "value": False
        }
    }


def main():
    template = generate_field_check_template()
    print(json.dumps(template, indent=2))
    print("\n[field_check] Enforcement: If constriction_path_viable is true, you MUST take that path.", file=sys.stderr)
    print("[field_check] You are forbidden from adding the new dependency/abstraction.", file=sys.stderr)


if __name__ == "__main__":
    main()
