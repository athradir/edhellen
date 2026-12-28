"""Approximate pedagogical Sindarin respelling, not recorded pronunciation.
See lexicon-sources.md and pronunciation-key.json for convention and limitations.
"""
import re
VPORT={'a':'ah','e':'eh','i':'ee','o':'oh','u':'oo','y':'ü','ë':'eh','ai':'igh','ei':'ay','ae':'aheh','oe':'oheh','au':'ow','aw':'ow','ui':'ooee','eu':'ehoo'}
for plain,acute,circum in zip('aeiouy','áéíóúý','âêîôûŷ'):
 VPORT[acute]=VPORT[plain]+':';VPORT[circum]=VPORT[plain]+'::'
def respell(txt):
 # Double consonants count as two; ordinary digraphs th/dh/ch are single consonants.
 def one(w):
  w=re.sub(r'[¹²³⁴⁵⁶⁷⁸⁹⁰]', '',w.casefold()).rstrip('-')
  w=re.sub(r'^i(?=[aeouáéóúâêôû])','j',w)
  tokens=re.findall(r'ai|ei|ae|oe|au|aw|ui|eu|ch|dh|th|ph|lh|rh|wh|ng|.',w)
  vowels=[i for i,t in enumerate(tokens) if t in VPORT]
  if not vowels:return w.upper()
  boundaries=[0]
  for v,n in zip(vowels,vowels[1:]):
   # onset maximally one consonant (or rh/lh, etc). Double consonants straddle boundary.
   boundaries.append(max(v+1,n-1))
  boundaries.append(len(tokens))
  heavy=False
  if len(vowels)>2:
   p=vowels[-2]; q=vowels[-1]
   heavy=len(tokens[p])>1 or ':' in VPORT[tokens[p]] or sum(2 if t in ('ng','ph') else 1 for t in tokens[p+1:q])>=2
  st=0 if len(vowels)<=2 else (len(vowels)-2 if heavy else len(vowels)-3)
  outs=[]
  for i,(a,b) in enumerate(zip(boundaries,boundaries[1:])):
   buf=''
   for k,t in enumerate(tokens[a:b],a):
    if t in VPORT:buf+=VPORT[t]
    elif t=='f' and (k==len(tokens)-1 or tokens[k+1] not in VPORT):buf+='v'
    elif t=='ph':buf+='ff' if 0<k<len(tokens)-1 and tokens[k-1] in VPORT and tokens[k+1] in VPORT else 'f'
    elif t=='ng':buf+='ng' if k==0 or k==len(tokens)-1 else 'ngg'
    else:buf+={'c':'k','ch':'kh','j':'y','ñ':'ng','þ':'th','ð':'dh'}.get(t,t)
   outs.append(buf.upper() if i==st else buf)
  return '-'.join(outs)
 return ' '.join(one(w) for w in txt.split())
