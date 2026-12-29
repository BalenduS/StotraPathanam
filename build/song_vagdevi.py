"""Sing-along data for Vagdevi Stavah.
Recording: Sangeeta Sharada (Sringeri), YouTube mrbe1rJTS7c, played through YouTube's own embedded player.
W: for each verse line, (piece as sung, full word, meaning). Pieces split only between whole aksharas.
TIMES were measured from the recording: voice separated from the instruments, then each piece aligned to it
with a multilingual speech model (MMS). Least certain: the third refrain of verse 1 (112-127 s)."""
YT='mrbe1rJTS7c'
REF=lambda first:[(first,"vAgdevI","Vagdevi, goddess of speech"),("vA~nChitaM","vA~nChitam","what I wish for"),("me","me","to me"),
 ("vitaratu","vitaratu","may she grant"),("tarasA","tarasA","swiftly"),
 ("shR^i~NgabhUbhR^i","shR^i~NgabhUbhR^it","the Sringa hill (Sringeri)"),("nnivAsA","nivAsA","she whose home it is")]
W=[
 [[("vAde","vAde","in debate"),("shaktipradAtrI","shaktipradAtrI","giver of power"),("praNata","praNata","those who bow"),("janatateH","janatateH","to that multitude of people"),("santataM","santatam","always"),("satsabhAyAM","satsabhAyAm","in the assembly of the learned")],
  [("prashnAnAM","prashnAnAm","of questions"),("dustarANA","dustarANAm","hard to get across"),("mapi","api","even"),("laghu","laghu","with ease"),("susamAdhAna","susamAdhAnam","a good answer"),("mAshveva","Ashu eva","at once"),("vaktum","vaktum","to speak")],
  [("vAgIshAdyaiH","vAgIshAdyaiH","by Brahma and the others"),("surAgryai","surAgryaiH","the foremost gods"),("rvividha","vividha","of many kinds"),("phalakR^ite","phalakR^ite","for the sake of boons"),("santataM","santatam","always"),("pUjyamAnA","pUjyamAnA","being worshipped")],
  REF("vAgdevI")],
 [[("vyAkhyAmudrA","vyAkhyAmudrA","the gesture of teaching"),("kShamAlA","akShamAlA","rosary"),("kalasha","kalasha","pot"),("sulikhitai","sulikhitaiH","with the well-written book"),("rAjada","rAjat","shining"),("mbhojapANiH","ambhojapANiH","she of the lotus hands")],
  [("kAvyA","kAvya","poetry"),("la~NkAra","ala~NkAra","poetics"),("mukhyeShvapi","mukhyeShu api","and the rest, too"),("nishitadhiyaM","nishitadhiyam","a sharp intellect"),("sarvashAstreShu","sarvashAstreShu","in all the shastras"),("tUrNam","tUrNam","quickly")],
  [("mUkebhyo.apyA","mUkebhyaH api","even to the mute"),("rdrachittA","ArdrachittA","tender-hearted"),("dishati","dishati","gives"),("karuNayA","karuNayA","out of compassion"),("yA","yA","she who"),("javAtsA","javAt sA","swiftly; she is"),("kR^ipAbdhi","kR^ipAbdhiH","an ocean of mercy")],
  REF("rvAgdevI")],
 [[("jADya","jADya","dullness"),("dhvAntA","dhvAnta","the darkness of"),("rkapa~Nkti","arkapa~NktiH","a row of suns (to it)"),("stanujita","tanujita","outdone by her form"),("rajanIkAnta","rajanIkAnta","the moon"),("garvA","garvA","its pride"),("gamAnAM","AgamAnAm","of the Vedas")],
  [("shIrShaiH","shIrShaiH","by the crowns (the Upanishads)"),("saMstUyamAnA","saMstUyamAnA","being praised"),("munivara","munivara","great sages"),("nikaraiH","nikaraiH","by hosts of"),("santataM","santatam","always"),("bhaktinamraiH","bhaktinamraiH","bowed in devotion")],
  [("kAruNyA","kAruNya","compassion"),("pAra","apAra","shoreless"),("vArAnnidhi","vArAnnidhiH","ocean"),("ragatanayA","agatanayA","the mountain's daughter (Parvati)"),("sindhukanyA","sindhukanyA","the ocean's daughter (Lakshmi)"),("bhivAdyA","abhivAdyA","saluted by them")],
  REF("vAgdevI")],
]
# order sung: each verse, with its refrain line three times
PLAY=[(v,l) for v in range(3) for l in (0,1,2,3,3,3)]
# start of each piece in seconds, one row per entry in PLAY
TIMES=[
 [34.4,36.96,42.6,43.42,46.44,48.3],
 [53,55.8,59.22,60.16,60.66,63.44,64.94],
 [67.02,71.62,73.18,73.94,76.54,78.04],
 [83.16,85.68,87.76,89.24,90.22,92.6,94.32],
 [98.06,101.12,102.42,103.76,104.74,106.12,107.68],
 [112.14,115.84,117.24,118.56,119.58,122.64,124.62],
 [149.92,152.86,154.28,154.9,157.06,158.24],
 [161.78,163.66,165.04,167.26,170.92,173.48],
 [178.46,181.18,185.48,186.32,188.06,188.68,190.04],
 [191.38,195.08,196.5,197.92,198.94,200.72,202.44],
 [208.48,210.84,212.22,213.7,214.78,216.8,219.22],
 [223.95,228.5,229.9,231.3,232.42,234.38,236.76],
 [263.58,264.42,266.7,268,268.82,270.86,271.64],
 [277.02,279.28,283.96,285.02,287.46,289.48],
 [294.32,296.12,296.92,298.64,300.22,302.46],
 [306.38,310.64,312.3,313.78,314.82,316.54,318.44],
 [323.52,326.64,329.18,330.94,331.96,333.88,335.56],
 [340.08,343.4,345.36,347.14,348.14,350.46,352.22],
]
ENDS={5:127.8,11:241,17:359.6}   # singing stops, instruments only
import re
def syl(d): return len(re.findall(r'[अ-औक-ह](?!्)',re.sub('ऽ','',d)))
def build(dev,tel,iast,lines,tlines):
    """lines/tlines: the app's own Devanagari and Telugu lines, used to prove the pieces add up to the same text."""
    words=[]
    for v in range(3):
        words.append([])
        for l in range(4):
            src=lines[v][l];ps=[];pos=0;k=0
            for piece,full,mean in W[v][l]:
                d=dev(piece); assert src.startswith(d,pos),(v,l,piece,d,src[pos:])
                pos+=len(d); sp=src[pos:pos+1]==' '; pos+=sp; k+=syl(d)
                ps.append({'d':d,'t':tel(d),'s':int(sp),'fd':dev(full),'ft':tel(dev(full)),'r':iast(full),'m':mean})
            assert k==21,(v,l,k)     # Sragdhara: 21 syllables a line
            assert tlines[v][l].startswith(''.join(p['t']+' '*p['s'] for p in ps).rstrip()),(v,l)
            words[v].append({'w':ps,'end':src[pos:].strip()})
    seq=[]
    for p,(v,l) in enumerate(PLAY):
        assert len(TIMES[p])==len(W[v][l]),p
        seq+=[[p,c,t] for c,t in enumerate(TIMES[p])]
    assert [s[2] for s in seq]==sorted(s[2] for s in seq)
    return {'yt':YT,'title':'Sri Vagdevi Stava','by':'Chilkunda Sisters · Sangeeta Sharada, Sringeri','lines':words,
            'play':PLAY,'seq':seq,'ends':{str(p):t for p,t in ENDS.items()}}
