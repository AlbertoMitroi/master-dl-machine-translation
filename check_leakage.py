"""Dataset statistics and the data leakage that a random split over rows would cause.

Usage, after the notebook has downloaded the data:  python check_leakage.py data/ron-eng/ron.txt
"""
import random, re, statistics, sys, unicodedata

REPLACEMENTS = str.maketrans({"ş": "ș", "ţ": "ț", "Ş": "Ș", "Ţ": "Ț", "„": '"', "”": '"', "’": "'", "\xa0": " "})

def tokenize(text):
    text = unicodedata.normalize("NFC", text).translate(REPLACEMENTS).lower()
    return re.findall(r"\w+(?:'\w+)*|[^\w\s]", text)

rows = [line.split("\t") for line in open(sys.argv[1], encoding="utf-8").read().splitlines()]
pairs = [(tokenize(ro), tokenize(en)) for en, ro, _ in rows]
pairs = [(" ".join(ro), " ".join(en)) for ro, en in pairs if max(len(ro), len(en)) <= 18]
print("Pairs:", len(pairs))

for i, language in enumerate(("Romanian", "English")):
    sentences = [p[i].split() for p in pairs]
    print(f"{language}: {len({p[i] for p in pairs})} unique sentences, average length "
          f"{statistics.mean(map(len, sentences)):.1f} tokens, {len({t for s in sentences for t in s})} distinct word forms")

# Random 80/10/10 split over rows, repeated 20 times: how many test pairs contain a sentence seen in training?
shares = []
for seed in range(20):
    shuffled = pairs[:]
    random.Random(seed).shuffle(shuffled)
    train, test = shuffled[:int(.8 * len(pairs))], shuffled[int(.9 * len(pairs)):]
    seen_ro, seen_en = {ro for ro, _ in train}, {en for _, en in train}
    shares.append(sum(ro in seen_ro or en in seen_en for ro, en in test) / len(test))
print(f"Test pairs with a sentence already seen in training: {statistics.mean(shares):.1%} on average")
