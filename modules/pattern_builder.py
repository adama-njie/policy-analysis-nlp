def variants(name):
    out = set()
    out.add(name)
    out.add(name.lower())
    words = name.split()
    out.add(" ".join([w.capitalize() for w in words]))

    if len(words) > 1:
        out.add(" ".join(words[:2]))
        out.add(" ".join([words[0].capitalize(), words[1].capitalize()]))

    if name.isupper(): # check for acronyms
        out.add(name.title())

    return list(out)


def build_patterns(data):
    patterns = []

    for p in data["policies"]:
        for v in variants(p):
            patterns.append({"label": "POLICY", "pattern": v})

    for g in data["government"]:
        for v in variants(g):
            patterns.append({"label": "GOVERNMENT_BODY", "pattern": v})

    for s in data["stakeholders"]:
        for v in variants(s):
            patterns.append({"label": "STAKEHOLDER", "pattern": v})

    for i in data["indicators"]:
        for v in variants(i):
            patterns.append({"label": "INDICATOR", "pattern": v})

    for p in data["programs"]:
        for v in variants(p):
            patterns.append({"label": "PROGRAM", "pattern": v})

    for e in data["energy_terms"]:
        for v in variants(e):
            patterns.append({"label": "ENERGY_CARRIER", "pattern": v})

    return patterns
