"""Build PowerPoint <p:timing> XML for entrance animations.

steps: list of groups. Each group = {'trigger': 'load'|'click', 'items': [ {spid, effect, dur, node} ]}
  effect: 'fade' | 'float' | 'zoom' | 'fly'
  node:   'with' | 'after'   (within a group; first item of a click group is the click)
"""
from lxml import etree

NS = 'http://schemas.openxmlformats.org/presentationml/2006/main'


class Ids:
    def __init__(self):
        self.n = 2

    def __call__(self):
        self.n += 1
        return self.n


def _set_vis(spid, i):
    return (f'<p:set><p:cBhvr><p:cTn id="{i()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:to><p:strVal val="visible"/></p:to></p:set>')


def _fade(spid, dur, i):
    return (f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{i()}" dur="{dur}"/>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>')


def _anim(spid, dur, attr, frm, to, i):
    return (f'<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="{i()}" dur="{dur}" fill="hold"/>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>{attr}</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:tavLst><p:tav tm="0"><p:val><p:strVal val="{frm}"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="{to}"/></p:val></p:tav></p:tavLst></p:anim>')


PRESET = {'fade': (10, 0), 'float': (42, 0), 'zoom': (53, 16), 'fly': (2, 4)}


def _effect(it, node_type, i):
    spid, eff, dur = it['spid'], it['effect'], it.get('dur', 500)
    pid, sub = PRESET[eff]
    body = _set_vis(spid, i)
    if eff == 'fade':
        body += _fade(spid, dur, i)
    elif eff == 'float':
        body += _fade(spid, dur, i) + _anim(spid, dur, 'ppt_x', '#ppt_x', '#ppt_x', i) + _anim(spid, dur, 'ppt_y', '#ppt_y+0.1', '#ppt_y', i)
    elif eff == 'zoom':
        body += _anim(spid, dur, 'ppt_w', '0', '#ppt_w', i) + _anim(spid, dur, 'ppt_h', '0', '#ppt_h', i) + _fade(spid, dur, i)
    elif eff == 'fly':
        body += _anim(spid, dur, 'ppt_x', '#ppt_x', '#ppt_x', i) + _anim(spid, dur, 'ppt_y', '1+#ppt_h/2', '#ppt_y', i)
    return (f'<p:par><p:cTn id="{i()}" presetID="{pid}" presetClass="entr" presetSubtype="{sub}" fill="hold" nodeType="{node_type}">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{body}</p:childTnLst></p:cTn></p:par>')


def timing_xml(groups):
    i = Ids()
    out = []
    for g in groups:
        # split group into sub-pars at each 'after' boundary
        subs, cur = [], []
        for k, it in enumerate(g['items']):
            if k > 0 and it.get('node') == 'after':
                subs.append(cur)
                cur = []
            cur.append(it)
        if cur:
            subs.append(cur)
        outer_id = i()
        cond = '<p:cond delay="indefinite"/>'
        if g['trigger'] == 'load':
            cond += '<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>'
        inner, t = [], 0
        for si, sub in enumerate(subs):
            effs = []
            for k, it in enumerate(sub):
                if si == 0 and k == 0:
                    nt = 'clickEffect' if g['trigger'] == 'click' else 'afterEffect'
                elif k == 0:
                    nt = 'afterEffect'
                else:
                    nt = 'withEffect'
                effs.append(_effect(it, nt, i))
            inner.append(f'<p:par><p:cTn id="{i()}" fill="hold"><p:stCondLst><p:cond delay="{t}"/></p:stCondLst><p:childTnLst>{"".join(effs)}</p:childTnLst></p:cTn></p:par>')
            t += max(it.get('dur', 500) for it in sub)
        out.append(f'<p:par><p:cTn id="{outer_id}" fill="hold"><p:stCondLst>{cond}</p:stCondLst><p:childTnLst>{"".join(inner)}</p:childTnLst></p:cTn></p:par>')
    xml = (f'<p:timing xmlns:p="{NS}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
           f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{"".join(out)}</p:childTnLst></p:cTn>'
           f'<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
           f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
           f'</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
    return etree.fromstring(xml)


def attach(slide, groups):
    if not groups:
        return
    sld = slide._element
    t = timing_xml(groups)
    # timing goes after clrMapOvr / transition, at end of sld (before extLst)
    ext = sld.find(f'{{{NS}}}extLst')
    if ext is not None:
        ext.addprevious(t)
    else:
        sld.append(t)
