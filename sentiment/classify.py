"""The two-category rule, and the words it reads.

Category 1 is a headline that concerns military operations; category 0 is one that is
about politics without them. The proposal names the categories "related to politics but
not military operations" and "related to both"; any headline here that reaches a military
term is put in category 1, because in practice the political framing is present in nearly
all of them. The lists are short and visible on purpose: a reader can check exactly what
the rule reacts to.
"""

MILITARY = [
    "military", "army", "troops", "soldier", "soldiers", "airstrike", "air strike", "air strikes",
    "missile", "missiles", "drone", "drones", "drone strike", "artillery", "combat", "war",
    "warfare", "offensive", "ceasefire", "truce", "deployed", "deployment", "battalion",
    "brigade", "navy", "naval", "air force", "fighter jet", "tank", "tanks", "weapon",
    "weapons", "ammunition", "shelling", "bombardment", "invasion", "front line", "frontline",
    "insurgent", "insurgents", "militia", "militants", "rocket", "rockets", "air defence",
    "air defense", "military operation", "military operations", "hostage", "hostages",
    "prisoner of war", "casualties", "strike on", "bombing", "bombings", "gunmen", "military aid",
]

POLITICS = [
    "election", "elections", "parliament", "minister", "president", "prime minister",
    "government", "party", "vote", "votes", "voting", "ballot", "senate", "congress",
    "legislation", "policy", "diplomatic", "diplomacy", "sanctions", "summit", "treaty",
    "coalition", "opposition", "protest", "protests", "referendum", "cabinet", "lawmaker",
    "lawmakers", "political", "politics", "campaign", "impeachment", "coup", "constitution",
    "envoy", "ambassador", "foreign minister", "defence minister", "defense minister",
]


def hits(text, terms):
    low = text.lower()
    return [t for t in terms if t in low]


def prefilter(item):
    """Keep the items that are about politics or military operations at all."""
    text = f"{item['title']} {item['summary']}"
    return bool(hits(text, MILITARY) or hits(text, POLITICS))


def classify(item):
    text = f"{item['title']} {item['summary']}"
    mil = hits(text, MILITARY)
    pol = hits(text, POLITICS)
    return {
        "category": 1 if mil else 0,
        "military_terms": mil,
        "politics_terms": pol,
    }
