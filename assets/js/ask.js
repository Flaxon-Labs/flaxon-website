/* The Ask Flaxon box. Everything runs in the visitor's browser; nothing typed is sent anywhere. */
(function () {
    'use strict';
    const url = window.flaxonSiteUrl;
    const dialog = document.createElement('dialog');
    dialog.id = 'ask-dialog';
    dialog.setAttribute('aria-labelledby', 'ask-title');
    dialog.innerHTML = '<div class="ask-head"><h2 id="ask-title">Ask Flaxon</h2><button type="button" id="ask-close" aria-label="Close">×</button></div>'
        + '<p class="ask-note">A help search over prepared answers, not an AI chat. Paste a question or an error message.</p>'
        + '<form id="ask-form"><input id="ask-input" maxlength="300" autocomplete="off" aria-label="Your question" placeholder="How do I add login?"><button>Ask</button></form>'
        + '<div id="ask-results" aria-live="polite"></div>';
    document.body.append(dialog);
    const input = dialog.querySelector('#ask-input');
    const results = dialog.querySelector('#ask-results');
    let indexes = null;

    async function read(name) {
        const response = await fetch(url(`/data/ask/${name}.json`));
        if (!response.ok) throw new Error('unavailable');
        return window.FlaxonAsk.createIndex(await response.json());
    }
    async function load() {
        if (!indexes) indexes = Promise.all(['answers', 'docs', 'api'].map(read)).catch(error => {indexes = null; throw error;});
        return indexes;
    }
    function add(tag, text, parent = results) {
        const node = document.createElement(tag); node.textContent = text; parent.append(node); return node;
    }
    function show(heading, matches) {
        add('h3', heading);
        matches.forEach(({entry}) => {
            const card = add('article', ''); add('strong', entry.q[0], card);
            const text = add('p', '', card);
            entry.a.split('`').forEach((part, i) => add(i % 2 ? 'code' : 'span', part, text));
            const link = add('a', 'Read more', card); link.href = url('/' + entry.url);
        });
    }
    dialog.querySelector('#ask-form').addEventListener('submit', async event => {
        event.preventDefault();
        const question = input.value.trim();
        if (!question) return;
        results.replaceChildren();
        let answers, docs, api;
        try {[answers, docs, api] = await load();} catch (_) {add('p', 'The help box could not load. Try the search instead.'); return;}
        results.replaceChildren();
        const strong = answers(question);
        if (strong.length) {show('Answer', strong.slice(0, 1)); if (strong.length > 1) show('Also related', strong.slice(1));}
        else {
            const maybe = answers(question, 3, window.FlaxonAsk.MAYBE);
            if (maybe.length) show('Did you mean…?', maybe);
            else add('p', 'No answer found. Try other words.').className = 'ask-none';
            const pages = docs(question);
            if (pages.length) show('Related documentation', pages);
            else {const names = api(question); if (names.length) show('API reference', names);}
        }
        const report = add('a', 'Missing or wrong? Tell us on GitHub');
        report.href = 'https://github.com/Flaxon-Labs/flaxon-website/issues/new?title=' + encodeURIComponent('Ask Flaxon: missing answer');
        report.className = 'ask-report';
    });
    dialog.querySelector('#ask-close').addEventListener('click', () => dialog.close());
    window.openAskFlaxon = () => {dialog.showModal(); input.focus(); load().catch(() => {});};
})();
