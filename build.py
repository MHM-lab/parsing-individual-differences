"""Build the course homepage from course.py.
usage:  python3 build.py        (writes index.html and references.bib next to this file)
Needs only Python 3.8 or newer; no packages to install."""
import base64, html, os, re, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = 'https://mhm-lab.github.io'
C = {}
exec(open(os.path.join(HERE, 'course.py'), encoding='utf-8').read(), C)


def t(s):
    """Plain text with **bold** -> HTML."""
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(s))
    return re.sub(r'(?<![*\w])\*(?!\s)(.+?)\*(?!\w)', r'<em>\1</em>', s)  # *italic*


def link(r):
    return r[3] or 'https://scholar.google.com/scholar?q=' + urllib.parse.quote_plus(r[1])


TAGS = C['TAGS']
sessions = [s for _, ss in C['PARTS'] for s in ss]
for n, s in enumerate(sessions, 1):
    s['n'] = n
    if s.get('tag') and s['tag'] not in TAGS:
        raise SystemExit('Session %d: tag %r is not in TAGS' % (n, s['tag']))
col = lambda s: TAGS.get(s.get('tag'), '#4f7a37')

parts = ''
for k, (name, ss) in enumerate(C['PARTS'], 1):
    chips = ''.join("<a class='chip' href='#session-%d' style='--c:%s'><b>%d</b><span>%s</span></a>"
                    % (s['n'], col(s), s['n'], t(s.get('short') or s['title'])) for s in ss)
    parts += ("<li class='part%s'><div class='pl'><span>Part %d</span><strong>%s</strong></div><div class='chips'>%s</div></li>"
              % (' last' if k == len(C['PARTS']) else '', k, t(name), chips))
used = [g for g in TAGS if any(s.get('tag') == g for s in sessions)]
def ranges(ns):
    out, a = [], None
    for i, n in enumerate(ns):
        if a is None: a = n
        if i + 1 == len(ns) or ns[i + 1] != n + 1:
            out.append(str(a) if a == n else '%d–%d' % (a, n)); a = None
    return ', '.join(out)
nums = {g: [s['n'] for s in sessions if s.get('tag') == g] for g in used}
legend = ''.join("<span><i style='background:%s'></i>%s · %s</span>" % (TAGS[g], t(g), ranges(nums[g])) for g in used)

fmt = '<p>%s</p>' % t(C['FORMAT_TEXT'])
if C['BLOCKS']:
    label = ', '.join('%d minutes %s' % (m, l) for m, l in C['BLOCKS'])
    fmt += "<div class='timebar' role='img' aria-label='%s'>" % html.escape(label)
    for m, l in C['BLOCKS']:
        brk = 'break' in l.lower()
        fmt += "<div class='blk%s' style='--m:%d'><b>%s</b>%s</div>" % (' brk' if brk else '', m, m if brk else '%d min' % m, t(l))
    fmt += '</div>'
if C['FORMAT_STEPS']:
    fmt += "<ol class='steps'>" + ''.join('<li><small>%s</small><strong>%s</strong>: %s</li>' % (t(a), t(b), t(c)) for a, b, c in C['FORMAT_STEPS']) + '</ol>'
if C['FORMAT_NOTE']:
    fmt += "<p class='note'>%s</p>" % t(C['FORMAT_NOTE'])

ass = '<p>%s</p><table><thead><tr><th>Component</th><th>What it involves</th></tr></thead><tbody>%s</tbody></table>' % (
    t(C['ASSESSMENT_INTRO']), ''.join('<tr><td>%s</td><td>%s</td></tr>' % (t(a), t(b)) for a, b in C['ASSESSMENT']))
if C['ASSESSMENT_NOTE']:
    ass += '<p>%s</p>' % t(C['ASSESSMENT_NOTE'])

E = C.get('EXTRA')
extra = ''
if E:
    extra = ("\n<section class='section-card' id='%s'>\n<h2>%s</h2>\n<p>%s</p>\n<ul>%s</ul>\n</section>\n"
             % (html.escape(E['id']), t(E['title']), t(E['text']), ''.join('<li>%s</li>' % t(i) for i in E.get('items', []))))

pills = [('about', 'About'), ('arc', 'Structure'), ('format', 'Format'), ('assessment', 'Assessment')]
if E: pills.append((E['id'], E.get('pill') or E['title']))
pills += [('schedule', 'Schedule'), ('sessions-list', 'Readings')]
if C.get('SPEAKERS'): pills.append(('speakers', 'Speakers'))
if C.get('WORKSHOPS'): pills.append(('hands-on', 'Hands-on'))
pills = ''.join('<li><a href="#%s">%s</a></li>' % (a, t(b)) for a, b in pills)


def photo(name):
    return base64.b64encode(open(os.path.join(HERE, 'photos', name), 'rb').read()).decode()


def reads(s, kind, rs):
    out = ''
    for k, r in enumerate(rs, 1):
        rid = 'S%d·%s%d' % (s['n'], kind, k)
        out += ("<li id='S%d-%s%d'><span class='rid' title='Session %d, %s paper %d'>%s</span><span>%s. %s. <em>%s</em> · <a href='%s'>find</a></span></li>"
                % (s['n'], kind, k, s['n'], 'core' if kind == 'C' else 'optional', k, rid, t(r[0]), t(r[1]), t(r[2]), html.escape(link(r))))
    return "<ol class='reads'>%s</ol>" % out if out else '<p>None for this session.</p>'


lects, rows, bib = '', '', []
for k, (pname, ss) in enumerate(C['PARTS'], 1):
    for s in ss:
        sp = (C.get('SPEAKERS') or {}).get(s.get('tag'))
        by = ("<p class='by'><img src='data:image/jpeg;base64,%s' alt='' width='28' height='28'>%s %s</p>"
              % (photo(sp[3]), t(sp[0]), t(sp[1]))) if sp else ''
        about = "<p>%s</p>" % t(s['about']) if s.get('about') else ''
        body = (("<p class='sub'>%s</p>" + about.replace('%', '%%') + "<p><b>Guiding question:</b> %s</p>"
                "<h3>Core readings · read before the session</h3>%s<h3>Optional readings · go deeper</h3>%s")
                % (t(s['sub']), t(s['question']), reads(s, 'C', s['core']), reads(s, 'O', s['opt']))) + by
        lects += ("<details class='lec' id='session-%d' style='border-left-color:%s'><summary><span class='num' style='background:%s'>%d</span>"
                  "<span class='lt'>%s<small>Part %d · %s</small></span><span class='fld' style='color:%s'>%s</span></summary>%s</details>\n"
                  % (s['n'], col(s), col(s), s['n'], t(s['title']), k, t(pname), col(s), t(s.get('tag', '')), body))
        rows += ("<tr><td>%d</td><td><a href='#session-%d'>%s</a></td><td>%d · %s</td><td><i style='background:%s'></i>%s</td><td>%d</td><td>%d</td></tr>"
                 % (s['n'], s['n'], t(s['title']), k, t(pname), col(s), t(s.get('tag', '')), len(s['core']), len(s['opt'])))
        for kind, rs in (('C', s['core']), ('O', s['opt'])):
            for j, r in enumerate(rs, 1):
                key = re.sub(r'\W', '', r[0].split()[0]) + (re.findall(r'\d{4}', r[0]) or [''])[0] + 'S%d%s%d' % (s['n'], kind, j)
                bib.append('@article{%s,\n  author = {%s},\n  title = {{%s}},\n  journal = {%s},\n  note = {Course reading S%d-%s%d},\n  url = {%s}\n}'
                           % (key, re.sub(r'\s*\(\d{4}\)', '', r[0]).replace(' & ', ' and ').replace(' et al.', ' and others'),
                              r[1], r[2], s['n'], kind, j, link(r)))
schedule = ("<div class='scroll'><table class='sched'><thead><tr><th>#</th><th>Session</th><th>Part</th><th>%s</th>"
            "<th>Core</th><th>Optional</th></tr></thead><tbody>%s</tbody></table></div>" % (html.escape(C.get('TAG_LABEL', 'Topic')), rows))

speakers = ''
if C.get('SPEAKERS'):
    for g, (first, last, role, img, bio) in C['SPEAKERS'].items():
        lab = ('Sessions %s' if len(nums.get(g, [])) > 1 else 'Session %s') % ranges(nums.get(g, [])) if nums.get(g) else ''
        speakers += ("<div class='person'><img src='data:image/jpeg;base64,%s' alt='Photo of %s %s' width='84' height='84'><div>"
                     "<h3 class='name'><span class='first'>%s</span> <span class='last'>%s</span></h3>"
                     "<p class='role'>%s · <span class='who'><i style='background:%s'></i>%s</span></p><p>%s</p></div></div>"
                     % (photo(img), t(first), t(last), t(first), t(last), t(role), TAGS.get(g, '#4f7a37'), lab, t(bio)))
    speakers = ("<section class='section-card' id='speakers'>\n<h2>Speakers</h2>\n<p>All speakers are members of the "
                "<a href='%s/people/'>Laboratory for Mental Health Mapping</a>, Friedrich Schiller University Jena.</p>\n"
                "<div class='people'>%s</div>\n</section>" % (LAB, speakers))
workshops = ''
if C.get('WORKSHOPS'):
    workshops = ("<section class='section-card' id='hands-on'>\n<h2>Hands-on workshops</h2>\n<p>Alongside the lectures you work "
                 "with real brain data in Python notebooks. Materials are shared in class.</p>\n<div class='ws'>%s</div>\n</section>"
                 % ''.join("<div class='w'><span>%s</span><strong>%s</strong>%s</div>" % (t(a), t(b), t(c)) for a, b, c in C['WORKSHOPS']))


def growth_chart():
    """Small illustrative brain growth chart (centile bands, one person far below)."""
    import math, random
    W, H, L, R, T, B = 520, 330, 40, 505, 18, 285
    mu = lambda a: 0.62 + 0.30 * math.exp(-((a - 24) / 26) ** 2) - 0.004 * max(0, a - 40)
    sd = lambda a: 0.055 + 0.0006 * a
    X = lambda a: L + a / 90 * (R - L)
    Y = lambda v: B - (v - 0.30) / 0.70 * (B - T)
    ages = [i * 1.5 for i in range(61)]
    line = lambda z: 'M' + ' L'.join('%.1f,%.1f' % (X(a), Y(mu(a) + z * sd(a))) for a in ages)
    band = lambda z1, z2: 'M' + ' L'.join(['%.1f,%.1f' % (X(a), Y(mu(a) + z2 * sd(a))) for a in ages] +
                                          ['%.1f,%.1f' % (X(a), Y(mu(a) + z1 * sd(a))) for a in reversed(ages)]) + 'Z'
    rnd = random.Random(7)
    dots = ''.join('<circle cx="%.1f" cy="%.1f" r="3.6"/>' % (X(a), Y(mu(a) + z * sd(a)))
                   for a, z in [(rnd.uniform(3, 88), rnd.gauss(0, .85)) for _ in range(60)])
    px, py, my = X(60), Y(mu(60) - 2.4 * sd(60)), Y(mu(60))
    svg = ('<svg viewBox="0 0 %d %d" role="img" aria-label="Brain growth chart: healthy centile bands across age, with one person far below the expected range">'
           '<path class="b3" d="%s"/><path class="b2" d="%s"/><path class="b1" d="%s"/>%s<g class="dots">%s</g>'
           '<line class="dev" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><circle class="me" cx="%.1f" cy="%.1f" r="8"/>'
           '<text class="lab" x="%.1f" y="%.1f" text-anchor="end">one person, z = −2.4</text>'
           '<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>%s<text class="tick" x="%d" y="%d" text-anchor="end">age (years)</text></svg>'
           % (W, H, band(-1.96, 1.96), band(-1.28, 1.28), band(-.67, .67),
              ''.join('<path class="cl%s" d="%s"/>' % (' med' if z == 0 else '', line(z)) for z in (-1.96, -1.28, -.67, 0, .67, 1.28, 1.96)),
              dots, px, my, px, py - 9, px, py, px - 15, py + 6, L, B, R, B,
              ''.join('<text class="tick" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (X(a), B + 22, a) for a in (0, 20, 40, 60, 80)),
              R, B + 42))
    return ("<figure class='chart'>%s<figcaption>A brain “growth chart”: bands show the healthy range by age. Illustrative data.</figcaption></figure>" % svg)


figure = growth_chart() if C.get('HERO_FIGURE') else ''

logo = base64.b64encode(open(os.path.join(HERE, 'logo.png'), 'rb').read()).decode()
page = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
fill = dict(TITLE=t(C['TITLE']), SUBTITLE=t(C['SUBTITLE']), LEAD=t(C['LEAD']), META=t(C['META']), SLUG=html.escape(C['SLUG']),
            ABOUT=t(C['ABOUT']), OUTCOMES=''.join('<li>%s</li>' % t(o) for o in C['OUTCOMES']), PARTS=parts, LEGEND=legend,
            FORMAT=fmt, ASSESSMENT=ass, EXTRA=extra, PILLS=pills, SCHEDULE=schedule, SESSIONS=lects, LOGO=logo, LAB=LAB,
            FIGURE=figure, SPEAKERS=speakers, WORKSHOPS=workshops, FORMAT_TITLE=t(C.get('FORMAT_TITLE', 'How every session works')))
for k, v in fill.items():
    page = page.replace('{{%s}}' % k, v)
assert '{{' not in page, re.findall(r'\{\{\w+\}\}', page)
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(page)
open(os.path.join(HERE, 'references.bib'), 'w', encoding='utf-8').write(
    '%% %s: course readings (MHM Lab)\n\n' % C['TITLE'] + '\n\n'.join(bib) + '\n')
print('index.html: %d sessions, %d readings  ->  https://mhm-lab.github.io/%s/' % (len(sessions), len(bib), C['SLUG']))
