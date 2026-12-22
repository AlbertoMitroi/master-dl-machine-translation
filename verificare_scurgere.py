"""Statistici despre date și scurgerea pe care ar produce-o o împărțire aleatoare pe rânduri.

Rulare, după ce notebook-ul a descărcat datele:  python verificare_scurgere.py date/ron-eng/ron.txt
"""
import sys,re,random,unicodedata,statistics as st
T=str.maketrans({"ş":"ș","ţ":"ț","Ş":"Ș","Ţ":"Ț","„":'"',"”":'"',"’":"'","\xa0":" "})
tok=lambda x: re.findall(r"\w+(?:'\w+)*|[^\w\s]",unicodedata.normalize("NFC",x).translate(T).lower())
P=[(b,a) for a,b,_ in (l.split('\t') for l in open(sys.argv[1],encoding='utf-8').read().splitlines())]
P=[p for p in P if max(len(tok(p[0])),len(tok(p[1])))<=18]
K=[(' '.join(tok(a)),' '.join(tok(b))) for a,b in P]
print('perechi',len(K),'ro unice',len({a for a,_ in K}),'en unice',len({b for _,b in K}))
for i,n in((0,'ro'),(1,'en')):
    L=[len(k[i].split()) for k in K]; print(n,'medie',round(st.mean(L),1),'mediana',st.median(L),'vocab total',len({t for k in K for t in k[i].split()}))
r=[]
for s in range(20):
    x=K[:]; random.Random(s).shuffle(x); n=len(x); tr,te=x[:int(.8*n)],x[int(.9*n):]
    A={a for a,_ in tr}; B={b for _,b in tr}
    r.append((sum(a in A for a,_ in te)/len(te),sum(b in B for _,b in te)/len(te),sum(a in A or b in B for a,b in te)/len(te)))
print('scurgere la impartire aleatoare pe randuri (ro, en, oricare):',[f'{st.mean(c):.1%}' for c in zip(*r)])
