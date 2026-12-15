"""Week 10 (Tue 22 Dec 2026): one light Christmas post, all channels. Light (cream) first."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vizz_cards import card

R = os.path.join(HERE, "..", "..", "posts") + "/"

# ---- TUE 22 DEC · Before you log off: the January sales start on Boxing Day
p = R + "2026-12-22-boxing-day/22dec-boxing-day-%d.jpg"
os.makedirs(os.path.dirname(p), exist_ok=True)
card(p % 1, "cream", "BEFORE YOU LOG OFF",
     ["The January sales"], coral_last="start on Boxing Day.",
     head_size=66,
     body=["Shoppers are back on their", "phones on the 26th. Most", "ad accounts are still asleep."],
     closing=["Three things to set", "before the break."])
card(p % 2, "navy", "BEFORE THE BREAK",
     ["Set it now,"], coral_last="enjoy Christmas.",
     head_size=72,
     items=["Schedule sale ads for the 26th", "Take out Christmas dates",
            "Keep brand search running"],
     closing=["Merry Christmas", "from Vizz Ads."], gradient=True)

# ---- FRI 25 DEC · Christmas greeting (dark)
p = R + "2026-12-25-merry-christmas/25dec-merry-christmas.jpg"
os.makedirs(os.path.dirname(p), exist_ok=True)
card(p, "navy", "25 DECEMBER",
     ["Merry Christmas"], coral_last="from Vizz Ads.",
     head_size=72,
     body=["Thank you for reading,", "sharing and talking ads", "with us this year."],
     closing=["Back with new posts", "on 4 January."], gradient=True)

# ---- FRI 1 JAN · New Year greeting (light)
p = R + "2027-01-01-happy-new-year/01jan-happy-new-year.jpg"
os.makedirs(os.path.dirname(p), exist_ok=True)
card(p, "cream", "1 JANUARY 2027",
     ["Happy New Year"], coral_last="from Vizz Ads.",
     head_size=72,
     body=["Here's to a year of ads", "that pay their way, on", "Meta and Google."],
     closing=["New posts from", "4 January."])
