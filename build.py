"""Build the course homepage from course.py.
usage:  python3 build.py        (writes index.html and references.bib next to this file)
Needs only Python 3.8 or newer; no packages to install.
Shared MHM Lab course template: the same build.py and template.html are used by every lab course page."""
import base64, html, os, re, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = 'https://mhm-lab.github.io'
C = {}
exec(open(os.path.join(HERE, 'course.py'), encoding='utf-8').read(), C)
get = lambda k, d=None: C.get(k, d)
WORD = get('SESSION_WORD', 'Session')          # 'Session' or 'Lecture'
LETTER = WORD[0].upper()                         # reading IDs: S1·C1 or L1·C1
ANCHOR = WORD.lower()                            # #session-3 or #lecture-3


def t(s):
    """Plain text with **bold** and *italic* -> HTML."""
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(s))
    s = re.sub(r'(?<![*\w])\*(?!\s)(.+?)\*(?!\w)', r'<em>\1</em>', s)
    return re.sub(r'\[(.+?)\]\((.+?)\)', r"<a href='\2'>\1</a>", s)  # [text](link)


def link(r):
    return r[3] or 'https://scholar.google.com/scholar?q=' + urllib.parse.quote_plus(r[1])


TAGS = get('TAGS', {})
sessions = [s for _, ss in C['PARTS'] for s in ss]
for n, s in enumerate(sessions, 1):
    s['n'] = n
    if s.get('tag') and s['tag'] not in TAGS:
        raise SystemExit('%s %d: tag %r is not in TAGS' % (WORD, n, s['tag']))
col = lambda s: TAGS.get(s.get('tag'), '#4f7a37')


def ranges(ns):
    out, a = [], None
    for i, n in enumerate(ns):
        if a is None: a = n
        if i + 1 == len(ns) or ns[i + 1] != n + 1:
            out.append(str(a) if a == n else '%d–%d' % (a, n)); a = None
    return ', '.join(out)


# Key facts strip
facts = ''.join('<li><b>%s</b><span>%s</span></li>' % (t(a), t(b)) for a, b in get('FACTS', []))
facts = "<ul class='facts'>%s</ul>" % facts if facts else ''

# Course structure: parts with session chips, legend, threads
parts = ''
for k, (name, ss) in enumerate(C['PARTS'], 1):
    chips = ''.join("<a class='chip' href='#%s-%d' style='--c:%s'><b>%d</b><span>%s</span></a>"
                    % (ANCHOR, s['n'], col(s), s['n'], t(s.get('short') or s['title'])) for s in ss)
    parts += ("<li class='part%s'><div class='pl'><span>Part %d</span><strong>%s</strong></div><div class='chips'>%s</div></li>"
              % (' last' if k == len(C['PARTS']) else '', k, t(name), chips))
used = [g for g in TAGS if any(s.get('tag') == g for s in sessions)]
nums = {g: [s['n'] for s in sessions if s.get('tag') == g] for g in used}
legend = ''.join("<span><i style='background:%s'></i>%s · %s</span>" % (TAGS[g], t(g), ranges(nums[g])) for g in used)
threads = ''
if get('THREADS'):
    threads = "<h3>Threads across the course</h3><ul class='threads'>" + ''.join(
        "<li><strong>%s:</strong> %s <span class='tn'>%s</span></li>"
        % (t(a), t(c), ' '.join("<a class='mini' href='#%s-%d'>%d</a>" % (ANCHOR, n, n) for n in ns))
        for a, ns, c in C['THREADS']) + '</ul>'

# Session format
fmt = '<p>%s</p>' % t(C['FORMAT_TEXT'])
if get('BLOCKS'):
    label = ', '.join('%d minutes %s' % (m, l) for m, l in C['BLOCKS'])
    fmt += "<div class='timebar' role='img' aria-label='%s'>" % html.escape(label)
    for m, l in C['BLOCKS']:
        brk = 'break' in l.lower()
        fmt += "<div class='blk%s' style='--m:%d'><b>%s</b>%s</div>" % (' brk' if brk else '', m, m if brk else '%d min' % m, t(l))
    fmt += '</div>'
if get('FORMAT_STEPS'):
    fmt += "<ol class='steps'>" + ''.join('<li><small>%s</small><strong>%s</strong>: %s</li>' % (t(a), t(b), t(c)) for a, b, c in C['FORMAT_STEPS']) + '</ol>'
if get('FORMAT_NOTE'):
    fmt += "<p class='note'>%s</p>" % t(C['FORMAT_NOTE'])

# Assessment
ass = '<p>%s</p><table><thead><tr><th>Component</th><th>What it involves</th></tr></thead><tbody>%s</tbody></table>' % (
    t(C['ASSESSMENT_INTRO']), ''.join('<tr><td>%s</td><td>%s</td></tr>' % (t(a), t(b)) for a, b in C['ASSESSMENT']))
if get('ASSESSMENT_NOTE'):
    ass += '<p>%s</p>' % t(C['ASSESSMENT_NOTE'])

# Optional extra section: text, then a list and/or a two-column table, then a closing paragraph
EXTRAS = get('EXTRAS') or ([get('EXTRA')] if get('EXTRA') else [])
extra = ''
for E in EXTRAS:
    body = '<p>%s</p>' % t(E['text'])
    if E.get('items'):
        body += '<ul>%s</ul>' % ''.join('<li>%s</li>' % t(i) for i in E['items'])
    if E.get('table'):
        h1, h2 = E.get('table_head', ('', ''))
        body += '<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table>' % (
            t(h1), t(h2), ''.join('<tr><td>%s</td><td>%s</td></tr>' % (t(a), t(b)) for a, b in E['table']))
    if E.get('after'):
        body += '<p>%s</p>' % t(E['after'])
    sub = "<h3 id='%s'>%s</h3>%s" % (html.escape(E['id']), t(E['title']), body)
    if E.get('in') == 'assessment': ass += sub
    elif E.get('in') == 'format': fmt += sub
    else: extra += "\n<section class='section-card' id='%s'>\n<h2>%s</h2>\n%s\n</section>\n" % (html.escape(E['id']), t(E['title']), body)

# Menu at the top
pills = [('about', 'About'), ('arc', 'Structure'), ('format', 'Sessions'), ('assessment', 'Assessment')]
pills += [(E['id'], E.get('pill') or E['title']) for E in EXTRAS if E.get('in') not in ('format', 'assessment')]
pills += [('readings', 'Readings')]
if get('SPEAKERS'): pills.append(('speakers', 'Speaker' if len(C['SPEAKERS']) == 1 else 'Speakers'))
if get('WORKSHOPS'): pills.append(('hands-on', 'Hands-on'))
pills = ''.join('<li><a href="#%s">%s</a></li>' % (a, t(b)) for a, b in pills)
pills += '<li><a href="references.bib">All references (BibTeX)</a></li>'


def photo(name):
    """Photos are separate files in photos/ (not embedded), so the page stays small and loads fast."""
    if not os.path.exists(os.path.join(HERE, 'photos', name)):
        raise SystemExit('Photo not found: photos/%s' % name)
    return 'photos/' + name


def reads(s, kind, rs):
    out = ''
    for k, r in enumerate(rs, 1):
        rid = '%s%d·%s%d' % (LETTER, s['n'], kind, k)
        note = "<br><span class='what'>%s</span>" % t(r[4]) if len(r) > 4 and r[4] else ''
        out += ("<li id='%s%d-%s%d'><span class='rid' title='%s %d, %s paper %d'>%s</span><div><b>%s</b> <a href='%s'>%s</a> <em>%s</em>%s</div></li>"
                % (LETTER, s['n'], kind, k, WORD, s['n'], 'core' if kind == 'C' else 'optional', k, rid,
                   t(r[0]), html.escape(link(r)), t(r[1]), t(r[2]), note))
    return "<ol class='reads%s'>%s</ol>" % (' opt' if kind == 'O' else '', out)


lects, rows, bib = '', '', []
for k, (pname, ss) in enumerate(C['PARTS'], 1):
    lects += "<h3 class='parthead'><span>Part %d</span>%s</h3>\n" % (k, t(pname))
    for s in ss:
        # Speaker of this session, always shown in the same place: directly under the title.
        # Taken from speaker='Key', else from the tag when the tag is a speaker, else the course's only speaker.
        SP = get('SPEAKERS') or {}
        key = s.get('speaker') or (s.get('tag') if s.get('tag') in SP else (next(iter(SP)) if len(SP) == 1 else None))
        sp = SP.get(key)
        body = ("<p class='by'><img src='%s' alt='' width='26' height='26' loading='lazy'><span>%s %s</span></p>"
                % (photo(sp[3]), t(sp[0]), t(sp[1]))) if sp else ''
        if s.get('sub'): body += "<p class='sub'>%s</p>" % t(s['sub'])
        if s.get('about'): body += '<p>%s</p>' % t(s['about'])
        if s.get('question'): body += "<p class='q'><b>Guiding question:</b> %s</p>" % t(s['question'])
        body += reads(s, 'C', s['core']) if s['core'] else ''
        if s['opt']:
            body += "<details><summary>Optional readings (%d)</summary>%s</details>" % (len(s['opt']), reads(s, 'O', s['opt']))
        # The label on the right shows the topic or field; it is left out when the tag is the speaker (already shown below the title).
        tag = "<span class='fld' style='color:%s'>%s</span>" % (col(s), t(s['tag'])) if s.get('tag') and s.get('tag') not in SP else ''
        lects += ("<article class='lec' id='%s-%d' style='border-left-color:%s'><header><span class='num' style='background:%s'>%d</span>"
                  "<h4>%s</h4>%s</header>%s</article>\n" % (ANCHOR, s['n'], col(s), col(s), s['n'], t(s['title']), tag, body))
        rows += ("<tr><td>%d</td><td><a href='#%s-%d'>%s</a></td><td>%d · %s</td><td><i style='background:%s'></i>%s</td><td>%d</td><td>%d</td></tr>"
                 % (s['n'], ANCHOR, s['n'], t(s['title']), k, t(pname), col(s), t(s.get('tag', '')), len(s['core']), len(s['opt'])))
        for kind, rs in (('C', s['core']), ('O', s['opt'])):
            for j, r in enumerate(rs, 1):
                key = re.sub(r'\W', '', r[0].split()[0]) + (re.findall(r'\d{4}', r[0]) or [''])[0] + '%s%d%s%d' % (LETTER, s['n'], kind, j)
                bib.append('@article{%s,\n  author = {%s},\n  title = {{%s}},\n  journal = {%s},\n  note = {Course reading %s%d-%s%d},\n  url = {%s}\n}'
                           % (key, re.sub(r'\s*\(\d{4}\)', '', r[0]).replace(' & ', ' and ').replace(' et al.', ' and others'),
                              r[1], r[2], LETTER, s['n'], kind, j, link(r)))
schedule = ("<div class='scroll'><table class='sched'><thead><tr><th>#</th><th>%s</th><th>Part</th><th>%s</th>"
            "<th>Core</th><th>Optional</th></tr></thead><tbody>%s</tbody></table></div>"
            % (WORD, html.escape(get('TAG_LABEL', 'Topic')), rows))
key = ("<p class='key'><b>Reading IDs</b> <span><span class='rid'>{L}6·C1</span> = {W} 6, core paper 1</span> "
       "<span><span class='rid'>{L}6·O2</span> = {W} 6, optional paper 2</span> {use}</p>").format(
    L=LETTER, W=WORD, use=t(get('READING_ID_USE', 'Use them to refer to papers in class.')))

speakers = ''
if get('SPEAKERS'):
    for g, (first, last, role, img, bio) in C['SPEAKERS'].items():
        lab = ('%ss %s' if len(nums.get(g, [])) > 1 else '%s %s') % (WORD, ranges(nums.get(g, []))) if nums.get(g) else ''
        if not lab and len(C['SPEAKERS']) == 1: lab = 'All %ss' % WORD.lower()
        speakers += ("<div class='person'><img src='%s' alt='Photo of %s %s' width='84' height='84' loading='lazy'><div>"
                     "<h3 class='name'><span class='first'>%s</span> <span class='last'>%s</span></h3>"
                     "<p class='role'>%s · <span class='who'><i style='background:%s'></i>%s</span></p>%s</div></div>"
                     % (photo(img), t(first), t(last), t(first), t(last), t(role), TAGS.get(g, '#4f7a37'), lab, ('<p>%s</p>' % t(bio)) if bio else ''))
    intro = t(get('SPEAKERS_INTRO', '')) or ("All speakers are members of the <a href='%s/people/'>Laboratory for Mental Health "
                                            "Mapping</a>, Friedrich Schiller University Jena." % LAB)
    title = 'Speaker' if len(C['SPEAKERS']) == 1 else 'Speakers'
    speakers = ("<section class='section-card' id='speakers'>\n<h2>%s</h2>\n<p>%s</p>\n<div class='people'>%s</div>\n</section>"
                % (title, intro, speakers))
workshops = ''
if get('WORKSHOPS'):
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


figure = growth_chart() if get('HERO_FIGURE') else ''
subtitle = "<p class='subtitle'>%s</p>" % t(C['SUBTITLE']) if get('SUBTITLE') else ''

page = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
fill = dict(TITLE=t(C['TITLE']), PLAIN_TITLE=html.escape(C['TITLE']), SUBTITLE=subtitle, LEAD=t(C['LEAD']), META=t(C['META']),
            TEACHING_ID=html.escape(get('TEACHING_ID', C['SLUG'])), FACTS=facts,
            ABOUT=t(C['ABOUT']), OUTCOMES=''.join('<li>%s</li>' % t(o) for o in C['OUTCOMES']), PARTS=parts, LEGEND=legend,
            THREADS=threads, FORMAT=fmt, ASSESSMENT=ass, EXTRA=extra, PILLS=pills, SCHEDULE=schedule, KEY=key,
            READINGS_INTRO=t(get('READINGS_INTRO', 'Core readings are for everyone, before the session. Optional readings go deeper.')),
            SESSIONS=lects, LAB=LAB, FIGURE=figure, SPEAKERS=speakers, WORKSHOPS=workshops, WORD=WORD,
            FORMAT_TITLE=t(get('FORMAT_TITLE', 'How the sessions work')))
for k, v in fill.items():
    page = page.replace('{{%s}}' % k, v)
assert '{{' not in page, re.findall(r'\{\{\w+\}\}', page)
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(page)
open(os.path.join(HERE, 'references.bib'), 'w', encoding='utf-8').write(
    '%% %s: course readings (MHM Lab)\n\n' % C['TITLE'] + '\n\n'.join(bib) + '\n')
print('index.html: %d %ss, %d readings  ->  https://mhm-lab.github.io/%s/' % (len(sessions), WORD.lower(), len(bib), C['SLUG']))
