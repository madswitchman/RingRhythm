# RingRhythm a boxing app for better technique

from typing import List, Dict
import random

# lists help keep predictable order
# sets aren't ordered, use curly braces, and you cant use + to join sets, no duplicates
PUNCHES: List[str] = [
    "jab", "cross", "lead hook", "rear hook", "lead uppercut", 
    "rear uppercut" 
]

FOOTWORK: List[str] = [
    "step forward", "step back", "step left", "step right", 
    "half step forward", "half step back", "pivot left", 
    "pivot right", "switch step"
]

ATTACK: List[str] = [
    "check hook", "bolo punch", "body shot", "shovel hook", 
    "overhand","step in","step through", "shuffle forward", 
    "shuffle backward", "shuffle left","shuffle right", 
    "cut off", "step slide"
]

DEFEND: List[str] = [
    "parry", "slip","bob", "weave", "l-step", "v-step back", 
    "slide back", "pull back", "step off", "pivot out"
]

ANGLES: List[str] = [
    "step 45 in", "step 45 out", "circle left", "circle right", 
    "drop step", "pendulum step", "angle step"
]


COMBOS: List[str] = PUNCHES + FOOTWORK + ATTACK + DEFEND + ANGLES

CATEGORIES: Dict[str, List[str]] = {
    "punches": PUNCHES,
    "footwork": FOOTWORK,
    "attack": ATTACK,
    "defend": DEFEND,
    "angles": ANGLES,
}


def random_move() -> str:
    return random.choice(COMBOS)

__all__ = [
    "PUNCHES", "FOOTWORK", "ATTACK", "DEFEND", " ANGLES",
    "COMBOS", "CATEGORIES", "random_move"
]