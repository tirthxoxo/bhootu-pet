"""Bhootu behaviour engine: mood, activity choice, reminders, diary."""
import random
ACTIVITIES=["wander","sit_watch","perch","peek","chase_cursor","inspect","dance","nap","snow_play"]
LINES={"wander":"Exploring my little world.","sit_watch":"Watching you work. You got this.",
 "perch":"Best seat in the house.","dance":"Music on, worries off.","nap":"Five minute recharge.",
 "snow_play":"Snow day is best day.","chase_cursor":"That cursor is my roommate now."}
def next_activity(mood,energy,rng=None):
    rng=rng or random
    if energy<25: return "nap"
    if mood>=80: return rng.choice(["dance","wander","chase_cursor"])
    if mood<35: return rng.choice(["sit_watch","peek","perch"])
    return rng.choice(ACTIVITIES)
def mood_after(mood,event):
    delta={"feed":12,"play":15,"tap":6,"ignore":-4,"dance":10,"nap":8}.get(event,0)
    return max(0,min(100,mood+delta))
def due_reminders(reminders,now_hhmm):
    return [r for r in reminders if r.get("time")==now_hhmm and r.get("enabled",True)]
def diary_entry(activity,mood):
    return {"activity":activity,"mood":mood,"line":LINES.get(activity,"Just floating happily.")}
def streak(days_active):
    return {"days":days_active,"badge":"Best friends" if days_active>=7 else "Getting closer" if days_active>=3 else "New friend"}
