"""Chat widget: CSS + JS appended to the site's main.css / main.js by theme.py.

The widget searches assets/js/kb.json (built by kb.py) in the visitor's browser.
It has no server and no AI model: it only knows what is on this site.
"""

CSS = r'''
/* Chat assistant */
#chat-fab{position:fixed;right:20px;bottom:20px;z-index:30;width:56px;height:56px;border-radius:50%;border:none;cursor:pointer;
  background:var(--accent);color:#16302e;display:flex;align-items:center;justify-content:center;
  box-shadow:0 6px 20px rgba(0,0,0,.22);
  opacity:0;pointer-events:none;transform:translateY(18px);transition:transform .25s ease,opacity .25s ease}
#chat-fab.show{opacity:1;pointer-events:auto;transform:none}
#chat-fab.show:hover{transform:scale(1.06)}
#chat-fab svg{width:28px;height:28px}
#chat-panel{position:fixed;right:20px;bottom:88px;z-index:30;width:min(560px,calc(100vw - 24px));max-width:calc(100vw - 24px);height:min(720px,calc(100vh - 110px));max-height:calc(100vh - 110px);
  display:none;flex-direction:column;background:var(--bg);color:var(--fg);border:1px solid var(--card-border);border-radius:16px;
  box-shadow:0 14px 40px rgba(0,0,0,.28);overflow:hidden}
#chat-panel.open{display:flex}
.chat-head{padding:12px 16px;background:var(--navbg);border-bottom:1px solid var(--card-border);display:flex;align-items:flex-start;justify-content:space-between;gap:8px}
.chat-head b{display:block;font-size:15px}
.chat-head small{display:block;font-size:12px;color:var(--fg-soft);margin-top:2px}
.chat-close{background:none;border:none;color:var(--fg);font-size:20px;line-height:1;cursor:pointer;padding:2px 6px}
.chat-log{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px}
.chat-msg{max-width:90%;padding:9px 12px;border-radius:14px;font-size:14px;line-height:1.5;word-wrap:break-word}
.chat-msg.bot{align-self:flex-start;background:var(--btn-bg);border:1px solid var(--card-border)}
.chat-msg.me{align-self:flex-end;background:var(--accent);color:#16302e}
.chat-hit{margin-top:8px;padding-top:8px;border-top:1px solid var(--card-border)}
.chat-hit:first-child{margin-top:0;padding-top:0;border-top:none}
.chat-hit a{font-weight:600;color:var(--link)}
.chat-hit p{margin:3px 0 0;color:var(--fg-soft);font-size:13px}
.chat-note{font-size:12px;color:var(--fg-soft);margin-top:8px}
.chat-chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 10px}
.chat-chip{border:1px solid var(--accent);background:transparent;color:var(--fg);border-radius:999px;padding:5px 11px;font-size:12.5px;cursor:pointer}
.chat-chip:hover{background:var(--btn-bg-hover)}
.chat-form{display:flex;gap:8px;padding:10px 12px;border-top:1px solid var(--card-border)}
.chat-form input{flex:1;min-width:0;padding:9px 12px;border-radius:999px;border:1px solid var(--card-border);background:var(--card-bg);color:var(--fg);font-size:14px;font-family:inherit}
.chat-form button{border:none;border-radius:999px;background:var(--accent);color:#16302e;font-weight:600;padding:0 16px;cursor:pointer}
@media print{#chat-fab,#chat-panel{display:none}}
'''

JS = r'''
(function(){
  var src = document.currentScript && document.currentScript.src;
  if (!src) return;
  var ROOT = src.replace(/assets\/js\/main\.js.*$/, '');
  var EMAIL = 'mailto:yawar.pgn@gmail.com';
  var PAGE_NAMES = {works: 'Works', fieldwork: 'Fieldwork', publications: 'Publications', blog: 'Blog', news: 'News'};
  var PAGE_STARTERS = {
    works: ['What is your employment history?', 'Which projects and grants?', 'What are your editorial roles?', 'Do you teach?'],
    fieldwork: ['What fieldwork have you done?', 'Tell me about DAS installations', 'Have you worked in mines?'],
    publications: ['Papers about karst', 'Papers on landslides', 'Hydrogeophysics papers', 'Climate and water papers'],
    blog: ['Tell me about SeiBer', 'Tell me about the MASW training'],
    news: ['Tell me about the MASW training', 'What is new?']};
  var rel = location.pathname.slice(new URL(ROOT).pathname.length);
  var SEG = rel.split('/')[0];
  if (!PAGE_NAMES[SEG]) SEG = '';
  var STARTERS = PAGE_STARTERS[SEG] || ['What are your skills?', 'Are you available?', 'Can you help with scientific writing?',
    'Can you run workshops or courses?', 'Do you work with students?', 'Tell me about your dam monitoring work'];
  var STOP = ('a an the and or of to in on for with is are was were be been do does did you your yours me my i we it its this that these those ' +
    'what which who whom how when where why can could would should will shall about any some tell please have has had at as by from into than then there ' +
    'yawar hussain').split(' ');
  var SYN = {paper:'publication', article:'publication', journal:'publication', publish:'publication',
    job:'employment', career:'employment', employer:'employment', hire:'available', hiring:'available',
    learn:'teach', school:'education', degree:'education', mine:'fieldwork', dam:'dam'};

  var entries = null, loading = false;

  function stem(w){
    if (w.length > 5 && /ing$/.test(w)) return w.slice(0, -3);
    if (w.length > 4 && /ed$/.test(w)) return w.slice(0, -2);
    if (w.length > 4 && /ies$/.test(w)) return w.slice(0, -3) + 'y';
    if (w.length > 4 && /(ss|x|z|ch|sh)es$/.test(w)) return w.slice(0, -2);
    if (w.length > 3 && /s$/.test(w) && !/ss$/.test(w)) return w.slice(0, -1);
    return w;
  }
  function tokens(s){
    var out = [];
    (s.toLowerCase().match(/[a-z0-9]+/g) || []).forEach(function(w){
      if (STOP.indexOf(w) >= 0) return;
      out.push(stem(SYN[w] || w));
    });
    return out;
  }
  function index(list){
    var df = {};
    list.forEach(function(e){
      var tf = {}, len = 0;
      [[e.t, 3], [e.k, 2], [e.x, 1]].forEach(function(p){
        tokens(p[0]).forEach(function(w){ tf[w] = (tf[w] || 0) + p[1]; len++; });
      });
      e._tf = tf; e._len = len;
      Object.keys(tf).forEach(function(w){ df[w] = (df[w] || 0) + 1; });
    });
    list._df = df; list._n = list.length;
    return list;
  }
  function search(q){
    var qt = tokens(q), seen = {}, res = [];
    qt = qt.filter(function(w){ return seen[w] ? false : (seen[w] = true); });
    entries.forEach(function(e){
      var s = 0;
      qt.forEach(function(w){
        if (e._tf[w]) s += Math.pow(Math.log(1 + entries._n / entries._df[w]), 2) * (1 + Math.log(e._tf[w]));
      });
      if (s > 0) {
        s = s / (1 + 0.1 * Math.log(1 + e._len));
        if (e.f) s *= 1.25;
        if (SEG && e.u.indexOf(SEG + '/') === 0) s *= 1.6;
        res.push({e: e, s: s, qt: qt});
      }
    });
    res.sort(function(a, b){ return b.s - a.s; });
    return res;
  }
  function snippet(text, qt){
    var low = text.toLowerCase(), at = -1, i;
    for (i = 0; i < qt.length && at < 0; i++) at = low.indexOf(qt[i]);
    var start = Math.max(0, at - 60);
    var s = text.slice(start, start + 240);
    return (start > 0 ? '... ' : '') + s + (start + 240 < text.length ? ' ...' : '');
  }
  function href(u){ return /^(https?:|mailto:)/.test(u) ? u : ROOT + u; }

  var fab = document.createElement('button');
  fab.id = 'chat-fab'; fab.type = 'button';
  fab.setAttribute('aria-label', "Ask about Yawar's work"); fab.setAttribute('aria-expanded', 'false');
  fab.innerHTML = '<svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 14h5l3-8 4 16 3-11 2 3h7"/></svg>';
  var panel = document.createElement('div');
  panel.id = 'chat-panel'; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Ask about Yawar');
  panel.innerHTML = '<div class="chat-head"><div><b>Ask about Yawar</b><small>Automated assistant. It only searches this website.</small></div>' +
    '<button class="chat-close" type="button" aria-label="Close chat">&times;</button></div>' +
    '<div class="chat-log" aria-live="polite"></div><div class="chat-chips"></div>' +
    '<form class="chat-form"><input type="text" autocomplete="off" placeholder="Type a question..." aria-label="Your question" maxlength="200"><button type="submit">Send</button></form>';
  document.body.appendChild(fab); document.body.appendChild(panel);
  // The robot appears only when the visitor reaches the bottom of the page
  // (or while the panel is open), so it never covers the content.
  function reveal(){
    var d = document.documentElement;
    var atBottom = window.innerHeight + window.scrollY >= d.scrollHeight - 360;
    fab.classList.toggle('show', atBottom || panel.classList.contains('open'));
  }
  window.addEventListener('scroll', reveal, {passive: true});
  window.addEventListener('resize', reveal);
  reveal();
  var log = panel.querySelector('.chat-log'), chips = panel.querySelector('.chat-chips'),
      input = panel.querySelector('input'), form = panel.querySelector('form');

  function bubble(who){
    var d = document.createElement('div'); d.className = 'chat-msg ' + who; log.appendChild(d);
    return d;
  }
  function say(text){ bubble('me').textContent = text; log.scrollTop = log.scrollHeight; }
  function note(parent, text){
    var n = document.createElement('div'); n.className = 'chat-note'; n.textContent = text; parent.appendChild(n);
  }
  function mailLink(parent){
    var a = document.createElement('a'); a.href = EMAIL; a.textContent = 'Email Yawar'; a.style.fontWeight = '600';
    parent.appendChild(a);
  }
  function reply(q){
    var b = bubble('bot');
    if (!entries) { b.textContent = 'The knowledge base could not be loaded. If you opened this page as a file, serve the site over http (python -m http.server) or visit the live site.'; return; }
    var t = tokens(q);
    if (/^(hi|hello|hey|hej|salam|good (morning|afternoon|evening))/i.test(q.trim()) && q.trim().split(' ').length <= 3) {
      b.textContent = "Hello! I can answer questions about Yawar's skills, projects, publications, teaching and availability. Try one of the suggestions below.";
      return;
    }
    var res = search(q);
    if (!res.length || res[0].s < 1.2) {
      b.textContent = "I only know what is on this website about Yawar's work, so I can't answer that one. For anything else, please email him directly. ";
      mailLink(b);
      return;
    }
    var top = res[0];
    if (top.e.f) {
      b.textContent = top.e.x + ' ';
      var u = top.e.u;
      var a = document.createElement('a'); a.href = href(u);
      a.textContent = /^mailto:/.test(u) ? 'Email Yawar' : 'See more';
      a.style.fontWeight = '600'; b.appendChild(a);
      return;
    }
    res.filter(function(r){ return r.s >= top.s * 0.5; }).slice(0, 3).forEach(function(r){
      var h = document.createElement('div'); h.className = 'chat-hit';
      var l = document.createElement('a'); l.href = href(r.e.u); l.textContent = r.e.t;
      if (/^https?:/.test(r.e.u)) { l.target = '_blank'; l.rel = 'noopener'; }
      var p = document.createElement('p'); p.textContent = snippet(r.e.x, r.qt);
      h.appendChild(l); h.appendChild(p); b.appendChild(h);
    });
    var hit = top.qt.filter(function(w){ return top.e._tf[w]; }).length;
    if (hit / top.qt.length <= 0.5) {
      var lead = document.createElement('div'); lead.textContent = "I don't have a direct answer to that. The closest content on this site:";
      lead.style.marginBottom = '8px'; b.insertBefore(lead, b.firstChild);
    }
    note(b, 'Ask something more specific, or email Yawar for details.');
  }
  function ask(q){
    q = q.trim(); if (!q) return;
    say(q); reply(q); log.scrollTop = log.scrollHeight;
  }
  function load(){
    if (entries || loading) return;
    loading = true;
    fetch(ROOT + 'assets/js/kb.json', {cache: 'no-cache'}).then(function(r){ return r.json(); })
      .then(function(j){ entries = index(j); }).catch(function(){ entries = null; loading = false; });
  }
  function open(){
    panel.classList.add('open'); fab.setAttribute('aria-expanded', 'true'); load();
    if (!log.children.length) {
      bubble('bot').textContent = SEG
        ? "Hi! You're on the " + PAGE_NAMES[SEG] + " page, so I'll focus on that, but I can answer questions about the whole site."
        : "Hi! I'm an automated assistant for this site. Ask about Yawar's skills, projects, publications, teaching or availability.";
      STARTERS.forEach(function(s){
        var c = document.createElement('button'); c.type = 'button'; c.className = 'chat-chip'; c.textContent = s;
        c.addEventListener('click', function(){ ask(s); }); chips.appendChild(c);
      });
    }
    input.focus();
  }
  function close(){ panel.classList.remove('open'); fab.setAttribute('aria-expanded', 'false'); fab.focus(); reveal(); }
  document.addEventListener('click', function(e){ if (e.target.closest('.ft-chat')) fab.click(); });
  fab.addEventListener('click', function(){ panel.classList.contains('open') ? close() : open(); });
  panel.querySelector('.chat-close').addEventListener('click', close);
  panel.addEventListener('keydown', function(e){ if (e.key === 'Escape') close(); });
  form.addEventListener('submit', function(e){ e.preventDefault(); ask(input.value); input.value = ''; });
})();
'''
