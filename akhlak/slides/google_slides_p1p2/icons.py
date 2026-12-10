import re,glob,sys
P='/mnt/skills/examples/iphone-widget-builder/phosphor/drawings.tsv'
d={}
for l in open(P):
    c=l.rstrip('\n').split('\t')
    if len(c)>2: d[c[0]]=c[2]
M={'activity':'pulse','chat':'chatcircle','home':'house'}
miss=set()
def rep(m):
    tag=m.group(0)
    name=re.search(r'name="([^"]+)"',tag).group(1)
    st=re.search(r'style="([^"]*)"',tag); st=st.group(1) if st else ''
    k=name.lower().replace('-','');k=M.get(k,k)
    if k not in d: miss.add(name); return tag
    paths=d[k]
    ps=''.join(f'<path fill="currentColor" d="{p}"/>' for p in [paths]) if not paths.startswith('<') else paths
    return f'<svg viewBox="0 0 256 256" style="display:block;{st}">{ps}</svg>'
for f in glob.glob(sys.argv[1]+'/*/project/slides/*.html'):
    t=open(f).read()
    n=re.sub(r'<x-icon\b[^>]*>(\s*</x-icon>)?',rep,t)
    if n!=t: open(f,'w').write(n)
print('missing',miss)
