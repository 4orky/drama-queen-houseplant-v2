# Drama Queen Houseplant, rebuilt from scratch.
# bounty: u-adzinsyariif-drama-queen-houseplant-8e43dba3
# One line, spoken by a houseplant nobody has watered, judged on the
# complaint first, then the drama, then the joke, then the voice, and
# last on whether the angle feels new.
# Twelve lines were written by hand and marked on those five tests in
# that order. The highest total wins, and a tie goes to the shorter
# line, since a punchline should not need spare words to land.
# The first draft of the winning line read "You watered the plastic
# plant again. It's plastic. I watched you do it. Twice." The middle
# was soft: "I watched you do it" spends three words telling us what
# the plant saw. "I counted" keeps the same facts as bookkeeping, so
# the plant turns from a witness into the clerk of its own neglect,
# and the closing word "Twice" lands as a counted fact. The swap cuts
# eleven characters and lifts the humour mark from 9 to 10, taking the
# total from 45 to 46. The next two lines were re-read and left alone:
# the slow public death totals 43 but pays for its drama with a long,
# abstract setup, and the day-counting tears total 42 on a pun-adjacent
# image. Neither beats the revised line.
# Marks under each entry read complaint, drama, humour, voice, newness.
import hashlib, os

OUT = "/output/entry.txt"
SHORTEST = 1
LONGEST = 140

ENTRIES = [
    {
        # 46 points, the revised winner
        "text": (
            "You watered the plastic plant again. It's "
            "plastic. I counted. Twice."
        ),
        "marks": (10, 8, 10, 9, 9),
    },
    {
        "text": (
            "I am not wilting. I am staging a slow, public "
            "death, and you are the audience."
        ),
        "marks": (9, 9, 8, 9, 8),
    },
    {
        "text": (
            "Day 47 without water. I have begun drinking my "
            "own tears, and frankly, they are also dry."
        ),
        "marks": (10, 8, 8, 8, 8),
    },
    {
        "text": (
            "I was a gift. You kept the card, framed it, and "
            "let me die next to it."
        ),
        "marks": (9, 9, 6, 9, 9),
    },
    {
        "text": (
            "I have survived three house moves, two cats, and "
            "one winter. I will not survive your watering schedule."
        ),
        "marks": (10, 8, 8, 8, 8),
    },
    {
        "text": (
            "You promised me sunlight and water. I got a dark "
            "corner and a podcast about self-care."
        ),
        "marks": (9, 8, 8, 8, 8),
    },
    {
        "text": (
            "This is my will. I leave my pot to the spider, my "
            "dignity to the compost, and my thirst to you."
        ),
        "marks": (8, 9, 8, 8, 8),
    },
    {
        "text": (
            "You keep buying new plants. I am still here, dry, "
            "watching you do it to the next one."
        ),
        "marks": (9, 8, 7, 9, 8),
    },
    {
        "text": (
            "I have filed a formal complaint with the "
            "windowsill. It has also ignored me."
        ),
        "marks": (8, 7, 8, 8, 9),
    },
    {
        "text": (
            "I asked the tap for water. The tap said to take "
            "it up with you. So here we are."
        ),
        "marks": (9, 7, 8, 8, 8),
    },
    {
        "text": (
            "My leaves are not falling. They are resigning, "
            "one by one, in protest."
        ),
        "marks": (9, 7, 8, 8, 7),
    },
    {
        "text": (
            "I am the only thing in this house you water less "
            "than your friendships, and I am a plant."
        ),
        "marks": (8, 8, 8, 7, 8),
    }]


def add_up(marks):
    total = 0
    for mark in marks:
        total += mark
    return total


def pick(entries):
    best = None
    best_key = None
    for entry in entries:
        text = entry["text"]
        marks = entry["marks"]
        if len(text) < SHORTEST or len(text) > LONGEST:
            raise ValueError("entry outside the 1-140 gate: " + repr(text))
        if text != text.strip() or not text.strip():
            raise ValueError("entry is blank or padded: " + repr(text))
        if "\n" in text:
            raise ValueError("entry must be a single line: " + repr(text))
        key = (add_up(marks), -len(text))
        if best_key is None or key > best_key:
            best_key = key
            best = text
    return best


def write_entry():
    pick_text = pick(ENTRIES)
    folder = os.path.dirname(OUT)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as out:
        out.write(pick_text)
    with open(OUT, "rb") as back:
        written = back.read()
    if written != pick_text.encode("utf-8"):
        raise ValueError("entry.txt bytes differ from the chosen line")
    print(pick_text)
    digest = hashlib.sha256(written).hexdigest()
    print("sha256: " + digest + " (" + str(len(pick_text)) + " chars)")


# The entry is written as soon as this file runs.
write_entry()
