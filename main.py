import json, os, re, sys
W = re.compile(r'[^\W_]+')
M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe',
     'angry': 'vent', 'excited': 'thrilling', 'lonely': 'company', 'bored': 'game'}

def words(s):
    return W.findall(s)

def names(s):
    return [x for x in words(s) if x != 'I' and x[0].isupper()]

def run(d):
    h = d['history']
    m = d['message']
    msg = {x.lower() for x in words(m) if len(x) > 2}
    rec = []
    for line in h:
        if line.startswith('user: '):
            t = line[6:]
            if any(x.lower() in msg for x in words(t) if len(x) > 2):
                for x in names(t):
                    if x not in rec:
                        rec.append(x)
    if rec:
        s = "Oh %s, %s, I remember %s." % (d['name'], M.get(d['mood'], 'here'), ', '.join(rec))
    else:
        s = "Oh %s, %s, I am here with you." % (d['name'], M.get(d['mood'], 'here'))
    prev = ''
    for line in reversed(h):
        if line.startswith('companion: '):
            prev = line[11:]
            break
    if [x.lower() for x in words(s)] == [x.lower() for x in words(prev)]:
        s += ' again'
    rem = []
    for x in names(m):
        if x not in rem:
            rem.append(x)
    return {'reply': s, 'remember': rem}

def go(d):
    return json.dumps(run(d)) + '\n'

if os.path.isdir('/input'):
    os.makedirs('/output', exist_ok=True)
    for f in sorted(os.listdir('/input')):
        if f.endswith('.in'):
            d = json.load(open('/input/' + f, encoding='utf-8'))
            open('/output/' + f[:-3] + '.out', 'w', encoding='utf-8').write(go(d))
elif len(sys.argv) > 1:
    d = json.load(open(sys.argv[1], encoding='utf-8'))
    if len(sys.argv) > 2:
        open(sys.argv[2], 'w', encoding='utf-8').write(go(d))
    else:
        sys.stdout.write(go(d))
else:
    sys.stdout.write(go(json.load(sys.stdin)))
