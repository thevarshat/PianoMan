keyn=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
mapp={"C":0,"D":2,"E":4,"F":5,"G":7,"A":9,"B":11}
SHORTHAND = {
    "maj": [0, 4, 7],
    "min": [0, 3, 7],
    "dim": [0, 3, 6],
    "aug": [0, 4, 8],
    "maj7": [0, 4, 7, 11],
    "min7": [0, 3, 7, 10],
    "7": [0, 4, 7, 10],
    "dim7": [0, 3, 6, 9],
    "hdim7": [0, 3, 6, 10],
    "minmaj7": [0, 3, 7, 11],
    "maj6": [0, 4, 7, 9],
    "min6": [0, 3, 7, 9],
    "9": [0, 4, 7, 10, 2],
    "maj9": [0, 4, 7, 11, 2],
    "min9": [0, 3, 7, 10, 2],
    "sus2": [0, 2, 7],
    "sus4": [0, 5, 7],
    "1": [0],
    "5": [0, 7],
}
myqual=["maj","min","sus4","sus2","min7","maj7"]
myshort=[SHORTHAND[q] for q in myqual]
nochord=72
tonetosemi={"1": 0, "2": 2, "3": 4, "4": 5, "5": 7, "6": 9, "7": 11, "9": 2, "11": 5, "13": 9}
def tellmapp(root):
    m=mapp[root[0]]
    for ch in root[1:]:
        m += 1 if ch == "#" else -1 if ch == "b" else 0
    return m % 12
def actualsemi(d):
    if d[0]=='#':
        return (tonetosemi[d[1:]] + 1) % 12
    elif d[0]=='b':
        return (tonetosemi[d[1:]] - 1) % 12
    else :
        return tonetosemi[d[0]]
def pitch_class(q):
    base, p, rest=q.partition('(')
    if base not in SHORTHAND:
        return 0
    if p:
        rest=rest[:-1]
    pcs = SHORTHAND[base].copy()
    try:
        for i in rest.split(','):
            i=i.strip()
            if not i :
                continue
            if i[0]=='*':
                pcs.remove(actualsemi(i[1:]))
            else:
                pcs.append(actualsemi(i))
    except:
        return None
    return pcs
def fornearest(a,b):
    intersection = [x for x in a if x in b]
    union = a + [x for x in b if x not in a]
    return len(intersection) / len(union)
def map_jazz(chd):
    if chd=='N':
        return nochord
    root,bass,q=chd.split('/')[0].partition(':')
    root=tellmapp(root)
    pcs=pitch_class(q) if q else SHORTHAND['maj']
    
    nearest = 0
    highest_score = -1.0

    for i, s in enumerate(myshort):
        score = fornearest(pcs, s)
        if score > highest_score:
            highest_score = score
            nearest = i
    return nearest*12+root
def names(c):
    return 'N' if c==nochord else f"{keyn[c%12]}:{myqual[c//12]}"
