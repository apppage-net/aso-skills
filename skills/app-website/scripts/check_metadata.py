#!/usr/bin/env python3
"""Check App Store or Google Play listing text against the store limits and rules.

Examples:
  python3 check_metadata.py --store app_store --name "Habitly: Habit Tracker" \
      --subtitle "Build routines that stick" --keywords "routine,goals,streak,daily,planner"
  python3 check_metadata.py --store google_play --title "Habitly: Habit Tracker" \
      --short "Track daily habits, build streaks and reach your goals" --full-file full.txt
  python3 check_metadata.py --json listing.json      # {"store": ..., "name": ..., ...}
  python3 check_metadata.py --self-test

Exit code 0 when there are no errors, 1 when there are errors. Warnings never fail.
Standard library only.
"""
import argparse
import json
import re
import sys
import unicodedata

LIMITS = {
    "app_store": {
        "name": 30, "subtitle": 30, "keywords": 100, "promotional_text": 170,
        "description": 4000, "whats_new": 4000,
    },
    "google_play": {
        "title": 30, "short_description": 80, "full_description": 4000, "release_notes": 500,
    },
}

APPLE_WASTED_KEYWORDS = {"app", "apps", "free", "iphone", "ipad", "ios", "apple", "the", "and", "for", "with", "a", "an", "of"}
PLAY_TITLE_BANNED = [
    r"\bbest\b", r"#\s*1\b", r"\bnumber one\b", r"\btop\b", r"\bfree\b", r"\bnew\b", r"\bhot\b",
    r"\bdownload now\b", r"\binstall now\b", r"\bsale\b", r"\bdiscount\b", r"\d+\s*% off", r"\$\s*\d",
]


def length(text):
    # Stores count user-perceived characters; NFC keeps composed letters as one.
    return len(unicodedata.normalize("NFC", text or ""))


def has_emoji(text):
    for ch in text or "":
        cat = unicodedata.category(ch)
        if cat == "So" or 0x1F000 <= ord(ch) <= 0x1FAFF or 0x2600 <= ord(ch) <= 0x27BF:
            return True
    return False


def words(text):
    return [w for w in re.findall(r"[^\W_]+", (text or "").lower())]


def singular(word):
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 3 and word.endswith("es") and word[-3] in "sxz":
        return word[:-2]
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def check(listing):
    store = listing.get("store")
    if store not in LIMITS:
        return [("error", "store", "store must be app_store or google_play")], []
    errors, notes = [], []

    def add(level, field, msg):
        errors.append((level, field, msg))

    for field, limit in LIMITS[store].items():
        value = listing.get(field)
        if value is None:
            continue
        n = length(value)
        notes.append((field, n, limit))
        if n > limit:
            add("error", field, f"{n} characters, limit {limit} (cut {n - limit})")
        elif field in ("name", "title", "subtitle", "short_description", "keywords") and n < limit * 0.6:
            add("warning", field, f"only {n} of {limit} characters used")

    if store == "app_store":
        kw = listing.get("keywords")
        if kw is not None:
            if re.search(r",\s", kw):
                add("warning", "keywords", "spaces after commas waste characters")
            terms = [t.strip().lower() for t in kw.split(",") if t.strip()]
            seen = {}
            for t in terms:
                if t in seen:
                    add("error", "keywords", f"'{t}' appears twice")
                seen[t] = True
            visible = set(words(listing.get("name"))) | set(words(listing.get("subtitle")))
            visible_singular = {singular(w) for w in visible}
            kw_words = [w for t in terms for w in words(t)]
            singular_seen = {}
            for w in kw_words:
                if w in visible:
                    add("warning", "keywords", f"'{w}' is already in the name or subtitle")
                elif singular(w) in visible_singular:
                    add("warning", "keywords", f"'{w}' is a plural/singular of a word in the name or subtitle")
                if w in APPLE_WASTED_KEYWORDS:
                    add("warning", "keywords", f"'{w}' adds little: Apple ignores or already covers it")
                s = singular(w)
                if s in singular_seen and singular_seen[s] != w:
                    add("warning", "keywords", f"'{w}' and '{singular_seen[s]}': keep one form")
                singular_seen.setdefault(s, w)
        for field in ("name", "subtitle"):
            if has_emoji(listing.get(field)):
                add("warning", field, "emoji in the name or subtitle are often rejected")

    if store == "google_play":
        for field in ("title", "short_description"):
            value = listing.get(field)
            if not value:
                continue
            if has_emoji(value):
                add("error" if field == "title" else "warning", field, "emoji: Google Play's metadata policy does not allow them in the title and discourages them here" if field != "title" else "emoji are not allowed in the title by Google Play's metadata policy")
            for pattern in PLAY_TITLE_BANNED:
                m = re.search(pattern, value, re.IGNORECASE)
                if m:
                    if field == "title":
                        add("error", field, f"'{m.group(0)}' is a ranking, price or promotional claim Google Play does not allow in the title")
                    else:
                        add("warning", field, f"'{m.group(0)}' reads as a ranking, price or promotional claim; Google Play discourages it here")
            letters = [c for c in value if c.isalpha()]
            if len(letters) >= 6 and all(c.isupper() for c in letters):
                add("warning", field, "ALL CAPS is not allowed unless it is the brand")
            if re.search(r"([!?.*~])\1{1,}", value):
                add("error", field, "repeated special characters are not allowed")
        full = listing.get("full_description")
        if full:
            counts = {}
            for w in words(full):
                if len(w) > 3:
                    counts[w] = counts.get(w, 0) + 1
            total = max(1, len(words(full)))
            for w, c in sorted(counts.items(), key=lambda x: -x[1])[:5]:
                if c >= 8 and c / total > 0.03:
                    add("warning", "full_description", f"'{w}' appears {c} times ({c * 100 // total}%): may read as keyword stuffing")
    return errors, notes


def report(listing):
    errors, notes = check(listing)
    print(f"Store: {listing.get('store')}")
    for field, n, limit in notes:
        print(f"  {field:<18} {n:>4} / {limit}")
    if not errors:
        print("OK: no problems found")
    for level, field, msg in errors:
        print(f"{level.upper():<8} {field}: {msg}")
    return 1 if any(level == "error" for level, _, _ in errors) else 0


def self_test():
    cases = [
        ({"store": "app_store", "name": "Habitly: Habit Tracker", "subtitle": "Build routines that stick",
          "keywords": "routine,goals,streak,daily,planner,reminder,checklist,focus,morning,self care"}, 0),
        ({"store": "app_store", "name": "Habitly", "keywords": "habit, habits,habit,free,app"}, 1),
        ({"store": "google_play", "title": "Best Habit Tracker #1 FREE"}, 1),
        ({"store": "google_play", "title": "Habitly: Habit Tracker", "short_description": "Track daily habits, build streaks and reach your goals"}, 0),
        ({"store": "google_play", "title": "Habit tracker 🔥"}, 1),
        ({"store": "app_store", "name": "x" * 31}, 1),
    ]
    failed = 0
    for listing, expected in cases:
        errors, _ = check(listing)
        got = 1 if any(level == "error" for level, _, _ in errors) else 0
        if got != expected:
            failed += 1
            print(f"FAIL {listing}: expected {expected}, got {got} {errors}")
    print("self-test passed" if not failed else f"self-test: {failed} failed")
    return 1 if failed else 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--store", choices=["app_store", "google_play"])
    p.add_argument("--json", help="JSON file with the listing fields")
    p.add_argument("--self-test", action="store_true")
    for field in sorted({f for limits in LIMITS.values() for f in limits}):
        flag = "--" + field.replace("_", "-")
        p.add_argument(flag, dest=field)
        p.add_argument(flag + "-file", dest=field + "_file", help=f"read {field} from a file")
    p.add_argument("--short", dest="short_description")
    p.add_argument("--full", dest="full_description")
    p.add_argument("--full-file", dest="full_description_file")
    a = p.parse_args()
    if a.self_test:
        return self_test()
    listing = {}
    if a.json:
        with open(a.json, encoding="utf-8") as f:
            listing = json.load(f)
    if a.store:
        listing["store"] = a.store
    for field in {f for limits in LIMITS.values() for f in limits}:
        value = getattr(a, field, None)
        path = getattr(a, field + "_file", None)
        if path:
            with open(path, encoding="utf-8") as f:
                value = f.read().strip()
        if value is not None:
            listing[field] = value
    if "store" not in listing:
        p.error("--store or a JSON file with \"store\" is required")
    return report(listing)


if __name__ == "__main__":
    sys.exit(main())
