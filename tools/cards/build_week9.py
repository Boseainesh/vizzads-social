"""Week 9 (15-18 Dec 2026), Meta and Google, green & pink brand colours. All four channels.
Instagram first slides: Tue 15 dark (navy), Thu 17 light (cream), Fri 18 dark (navy)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vizz_cards import card

R = os.path.join(HERE, "..", "..", "posts") + "/"

# ---- TUE 15 DEC · After peak: the quiet week after the last delivery date (dark first, question close)
p = R + "2026-12-15-quiet-week/15dec-quiet-week-%d.jpg"
card(p % 1, "navy", "AFTER PEAK",
     ["After your last", "delivery date,"], coral_last="what do your ads say?",
     head_size=68,
     body=["Most ads still say \"order in", "time for Christmas\" for", "another week."],
     closing=["Four changes,", "on Meta and Google."])
card(p % 2, "cream", "THE QUIET WEEK",
     ["Four changes for"], coral_last="the quiet week.",
     head_size=72,
     items=["Switch off anything dated", "Keep your brand search on",
            "Point to gift cards", "Build January's ads now"],
     closing=["What do your ads do", "after the last post day?"])

# ---- THU 17 DEC · After Black Friday: keep, refresh, stop (light first, free check close)
p = R + "2026-12-17-keep-refresh-stop/17dec-keep-refresh-stop-%d.jpg"
card(p % 1, "cream", "AFTER BLACK FRIDAY",
     ["Keep, refresh"], coral_last="or stop.",
     body=["Sort every season ad into", "one of three piles before", "January, on Meta and Google."],
     closing=["Here's how", "we sort them."])
card(p % 2, "navy", "THE AD GATES",
     ["Three piles,"], coral_last="one rule each.",
     items=["Keep: won on the idea", "Refresh: right idea, tired",
            "Stop: only won on discount"],
     closing=["See what rivals run, free:", "vizzads.com/competitor-ad-check"], gradient=True)

# ---- FRI 18 DEC · Year-end note: what we built in 2026 (dark first, free check close)
p = R + "2026-12-18-year-end/18dec-year-end-%d.jpg"
card(p % 1, "navy", "2026 AT VIZZ ADS",
     ["What we built"], coral_last="this year.",
     body=["We started in February.", "Ten months on, this is the", "system we run on."],
     closing=["Thank you for", "following along."])
card(p % 2, "cream", "BUILT IN 2026",
     ["Five things,"], coral_last="Meta and Google.",
     head_size=72,
     items=["Free Competitor Ad Check", "Ad Creative Analysis", "Ad Account Deep Audit",
            "The Creative Engine", "Ad gates + Monday list"],
     closing=["Start with the free check:", "vizzads.com/competitor-ad-check"])
