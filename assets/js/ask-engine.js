/* Ask Flaxon matching: plain keyword search over written answers. No AI model. */
(function (root) {
    'use strict';
    const STOP = new Set('a an the is are am be i my me you your it its do does did how what why where when which can could should would will to of in on for with and or not no from this that there here use using get have has please want need make new flaxon some each let show send way start brand my people others'.split(' '));
    const SYNONYMS = {signin: 'login', signup: 'register', authenticate: 'login', authentication: 'login', auth: 'login',
        db: 'database', databases: 'database', endpoint: 'route', endpoints: 'route', url: 'address', host: 'deploy', hosting: 'deploy',
        production: 'deploy', publish: 'deploy', picture: 'file', image: 'file', attachment: 'file', realtime: 'websocket', mail: 'email',
        setup: 'install', installing: 'install', remove: 'delete', modify: 'update', edit: 'update', fetching: 'fetch', error: 'error',
        crashes: 'crash', photo: 'file', picture: 'file', visitor: 'user', instantly: 'websocket', organise: 'split', organize: 'split', separate: 'split', administrator: 'admin', account: 'user', people: 'user', secrets: 'secret', relate: 'link', seeing: 'see', apply: 'run', save: 'create', record: 'row', user: 'user', frontend: 'teloce', blueprint: 'module', router: 'module', unittest: 'test', verify: 'check', fail: 'error'};

    function words(text) {
        const joined = text.toLowerCase().replace(/\b(sign|log)[\s-]?(in|on)\b/g, 'login').replace(/\bsign[\s-]?up\b/g, 'register');
        return (joined.match(/[a-z0-9_]+/g) || []).map(word => {
            if (SYNONYMS[word]) return SYNONYMS[word];
            let w = word;
            if (w.length > 4 && w.endsWith('ies')) w = w.slice(0, -3) + 'y';
            else if (w.length > 5 && w.endsWith('ing')) w = w.slice(0, -3);
            else if (w.length > 3 && w.endsWith('s') && !w.endsWith('ss')) w = w.slice(0, -1);
            return SYNONYMS[w] || w;
        }).filter(w => !STOP.has(w));
    }

    function oneEditApart(a, b) {
        if (Math.abs(a.length - b.length) > 1) return false;
        let i = 0;
        while (i < a.length && a[i] === b[i]) i++;
        if (a.length === b.length) {
            return a.slice(i + 1) === b.slice(i + 1) || (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2));
        }
        return a.length > b.length ? a.slice(i + 1) === b.slice(i) : a.slice(i) === b.slice(i + 1);
    }

    const THRESHOLD = 0.34, UNKNOWN = 3.5, CREDIT = 0.5;

    function createIndex(entries) {
        const docs = entries.map(entry => ({entry, phrases: entry.q.map(q => new Set(words(q))), answer: new Set(words(entry.a))}));
        const count = new Map();
        docs.forEach(doc => {
            const all = new Set(doc.answer);
            doc.phrases.forEach(phrase => phrase.forEach(w => all.add(w)));
            all.forEach(w => count.set(w, (count.get(w) || 0) + 1));
        });
        const weight = w => Math.log(1 + docs.length / (1 + (count.get(w) || 0)));

        return function search(query, limit = 3, minimum = THRESHOLD) {
            const terms = [...new Set(words(query))].map(term => {
                if (count.has(term) || term.length < 5) return term;
                return [...count.keys()].find(known => oneEditApart(term, known)) || term;
            });
            if (!terms.length) return [];
            // Words the bank has never seen count against a match, but not overwhelmingly.
            const total = terms.reduce((sum, w) => sum + (count.has(w) ? weight(w) : UNKNOWN), 0);
            return docs.map(doc => {
                let best = 0;
                doc.phrases.forEach(phrase => {
                    let hit = 0, inQuestion = 0;
                    terms.forEach(w => {
                        if (phrase.has(w)) {hit += weight(w); inQuestion++;}
                        else if (doc.answer.has(w)) hit += weight(w) * CREDIT;
                    });
                    if (!inQuestion) return;
                    const precision = inQuestion / Math.max(phrase.size, 1);
                    best = Math.max(best, (hit / total) * (0.75 + 0.25 * precision));
                });
                return {entry: doc.entry, score: best};
            }).filter(match => match.score >= minimum).sort((a, b) => b.score - a.score).slice(0, limit);
        };
    }

    const api = {createIndex, words, MAYBE: 0.2};
    if (typeof module !== 'undefined') module.exports = api;
    else root.FlaxonAsk = api;
})(this);
