"""Week 11 (4-8 Jan 2027): first week of the January mix. Founder voice, links in the first comment."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vizz_cards import card

R = os.path.join(HERE, "..", "..", "posts") + "/"

def path(folder, name):
    p = R + folder + "/" + name
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p

# ---- MON 4 JAN (LinkedIn catch-up) · The person on your call
f = "2027-01-04-person-on-the-call"
card(path(f, "04jan-person-on-the-call-1.jpg"), "navy", "HOW WE WORK",
     ["The person on"], coral_last="your call is in your account.",
     head_size=60,
     body=["No notes passed along.", "No fix on Thursday for a", "problem found on Monday."],
     closing=["Small leaks", "stay small."], gradient=True)

# ---- TUE 5 JAN · January reset
f = "2027-01-05-january-reset"
card(path(f, "05jan-january-reset-1.jpg"), "cream", "JANUARY RESET",
     ["Three things I check"], coral_last="after Christmas.",
     head_size=64,
     body=["Most ad accounts come back", "from the break still set up", "for December."],
     closing=["Here's my", "first 10 minutes."])
card(path(f, "05jan-january-reset-2.jpg"), "navy", "THE FIRST 10 MINUTES",
     ["Before you"], coral_last="spend in January.",
     head_size=70,
     items=["Turn off anything with Christmas dates",
            "Reset budgets to January demand",
            "Check who bids on your brand name"],
     closing=["On Meta", "and Google."], gradient=True)

# ---- THU 7 JAN · Read rivals' ads first
f = "2027-01-07-rivals-first"
card(path(f, "07jan-rivals-first-1.jpg"), "navy", "HOW I START",
     ["I read your rivals' ads"], coral_last="before I touch yours.",
     head_size=58,
     body=["Your customers see their", "ads next to yours. So that's", "where I look first."],
     closing=["Three things", "it tells me."], gradient=True)
card(path(f, "07jan-rivals-first-2.jpg"), "cream", "WHAT IT TELLS ME",
     ["What your rivals"], coral_last="leave open.",
     head_size=70,
     items=["What customers compare you with",
            "Which claims are already taken",
            "The angle nobody is using"],
     closing=["Then I open", "your account."])

# ---- FRI 8 JAN · The gap I find most (offer post, finding first)
f = "2027-01-08-brand-name-gap"
card(path(f, "08jan-brand-name-gap-1.jpg"), "cream", "THE GAP I FIND MOST",
     ["Rivals are bidding"], coral_last="on your brand name.",
     head_size=64,
     body=["Someone searches for you", "by name. A rival's ad sits", "above your own site."],
     closing=["Easy to miss.", "Easy to fix."])
card(path(f, "08jan-brand-name-gap-2.jpg"), "navy", "FREE, IN 48 HOURS",
     ["See what your"], coral_last="rivals are running.",
     head_size=66,
     items=["Their live ads on Meta and Google",
            "Who bids on your brand name",
            "The gaps you can fix this week"],
     closing=["Free Competitor", "Ad Check."], gradient=True)
