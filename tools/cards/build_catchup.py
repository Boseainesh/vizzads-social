"""Catch-up posts (sync: every post on every channel), green & pink brand colours.
Older posts re-rendered in the new colours; offer closes updated to the Free Competitor Ad Check."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vizz_cards import card

R = os.path.join(HERE, "..", "..", "posts") + "/"

# ---- MON 7 DEC · Five checks (first ran 23 Oct, IG/FB only) -> LinkedIn + X
p = R + "2026-12-07-five-checks/07dec-five-checks-%d.jpg"
card(p % 1, "navy", "BEFORE ANY CAMPAIGN",
     ["5 things we check", "before looking at"], coral_last="a single campaign.",
     head_size=68,
     items=["Tracking", "The goal", "Structure", "Creative", "Reach"],
     closing=["Any founder can run", "these in an afternoon."])
card(p % 2, "cream", "THE FIVE CHECKS",
     ["Five questions,"], coral_last="in this order.",
     head_size=68,
     items=["Is tracking telling the truth?", "What does the business need?",
            "Is the structure too split?", "How old is your best ad?",
            "New or returning buyers?"],
     closing=["Which one would", "worry you most?"])

# ---- MON 14 DEC · Tired ad or wrong audience (first ran 30 Oct, no LinkedIn) -> LinkedIn
p = R + "2026-12-14-tired-or-wrong-audience/14dec-tired-or-wrong-audience-%d.jpg"
card(p % 1, "cream", "RESULTS DROPPING?",
     ["Tired ad,", "or wrong"], coral_last="audience?",
     body=["Two different problems.", "Two different fixes."],
     closing=["Here's how to", "tell them apart."])
card(p % 2, "navy", "HOW TO TELL",
     ["Two problems,"], coral_last="two fixes.",
     body=["Tired: the same people keep", "seeing it, clicks are falling.",
           "Fix: a new idea, not new colours.", "",
           "Wrong audience: new people", "ignore it from day one.",
           "Fix: sharpen the message first."],
     closing=["Which one is", "yours right now?"])
