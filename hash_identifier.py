"""
Kamil Reyes: BUGMASTER | 2026
This is the python file that will contain the architecture for the hash identifier tool.

Identify what kind of hash a string is by analyzing the shape.
"""

# Begin the imports for the required modules - Standard Library
import argparse
import sys
from dataclasses import dataclass
from typing import Literal

from rich.console import Console
from rich.table import table

# Division Explanation
# Standard Libraries and Third-Party Libraries are to be
# separated by a single newline: (Follows PEP 8 conventions)
#
# argparse - CLI arg parser
# sys - Standard library for python interpreter
# dataclass - turns the class into a small record for efficiency
# Literal - type hint for the confidence outputs
# Console & Table - part of rich library

# The literal helps detect the typos to be proper values not any string
Confidence = Literal['high', 'medium', 'low']

# 'Why not use enum?' Literal is lightweight with no separate class definition
# Recommended; For bigger sets, use enum.

# This is the primary method that tool will return to the user after processing
# dataclass - a decorator that recieves those three attributes;
# 1. Algorithm
# 2. Confidence
# 3. Reason
# and generates a dunder init, repr and additional methods automatically instead of writing out the whole function!
# frozen=True stands for making the instance immutable to prevent other string hashes to be input after the obj has been created.
# slots=True is for memory optimization rather than using dunder dicts, tells python to allocate the fixed array to skip the dict steps.
@dataclass(frozen=True, slots=True)
class HashCandidate:
    """There will only be 1 possible id for the hash string ..."""
    algorithm: str
    confidence: Confidence
    reason: str

# This is the container for all the modern prefix rules that the tool references constantly
PREFIX_RULES: list[tuple[str, str, str]] = [
    # Argon2 family tree, popularly used since it won the 2015 Hashing Competition
    ("$argon2id$", "Argon2id", "modern PHC string, the current standard"),
    ("$argon2i$", "Argon2i", "PHC string, side-channel-resistant variant"),
    ("$argon2d$", "Argon2d", "PHC string, GPU-resistant variant"),

    # Bcrypt family tree, also popularity used for the past 15 years

    # Unix crypt3 family tree, linux distributions use this in their /etc/shadow file!

    # Yescrypt, a newer hashing formula default for some linux distributions

    # Phpass, it's used in WordPress, phpBB, and other PHP apps
    # Drupal 7
    # Scrypt since some implementations use encoding with it
    # Django defaults, very recognizable based on the prefix
    # LDAP password schemes, these are the older hashes with LDAP base64 payloads after the markers
]
