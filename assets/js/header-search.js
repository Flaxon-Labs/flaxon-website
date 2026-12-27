/** Safe full-text search across the complete generated documentation index. */
(function () {
    'use strict';
    let initialized = false;
    const siteUrl = path => window.flaxonSiteUrl ? window.flaxonSiteUrl(path) : path;
    async function initialize() {
        const container = document.getElementById('search-modal-container');
        const trigger = document.getElementById('search-trigger');
        if (!container || !trigger || initialized) return;
        initialized = true;
        try {
            const response = await fetch(siteUrl('/components/search-modal.html'));
            if (!response.ok) throw new Error('Search dialog could not load');
            container.innerHTML = await response.text();
            const dialog = container.querySelector('dialog');
            const input = container.querySelector('#search-input');
            const results = container.querySelector('#search-results-container');
            let pages = null;
            let loading = null;
            function hint(message) {
                results.replaceChildren(); const text = document.createElement('p');
                text.className = 'search-hint'; text.textContent = message; results.append(text);
            }
            async function readJson(path) {
                const response = await fetch(siteUrl(path));
                if (!response.ok) throw new Error('Search index could not load');
                return response.json();
            }
            // Titles and headings arrive first; full page text follows in the background.
            async function loadIndex() {
                if (!loading) loading = readJson('/data/search-lite.json').then(index => {
                    pages = index.pages;
                    readJson('/data/search-index.json').then(full => {
                        const text = new Map(full.pages.map(page => [page.url, page.content]));
                        pages.forEach(page => {page.content = text.get(page.url);});
                        if (dialog.open && input.value) search();
                    }).catch(() => {});
                }).catch(error => {loading = null; throw error;});
                return loading;
            }
            function score(page, query, terms) {
                const title = page.title.toLocaleLowerCase();
                const headings = page.headings.join(' ').toLocaleLowerCase();
                const all = [title, headings, page.section, page.content || page.excerpt].join(' ').toLocaleLowerCase();
                if (!terms.every(term => all.includes(term))) return 0;
                return 1 + (title.includes(query) ? 100 : 0) + terms.filter(term => title.includes(term)).length * 10
                    + terms.filter(term => headings.includes(term)).length * 3;
            }
            async function search() {
                const query = input.value.trim().toLocaleLowerCase();
                if (query.length < 2) {hint('Type at least two characters to search.'); return;}
                try {await loadIndex();} catch (_) {hint('Search is unavailable. Use the documentation directory.'); return;}
                if (input.value.trim().toLocaleLowerCase() !== query) return;
                const terms = query.split(/\s+/);
                const matches = pages.map(page => ({page, rank: score(page, query, terms)}))
                    .filter(match => match.rank).sort((a, b) => b.rank - a.rank).slice(0, 30);
                results.replaceChildren();
                if (!matches.length) {hint('No matching pages. Try another search.'); return;}
                ['Learn', 'Docs', 'API'].forEach(area => {
                    const found = matches.filter(match => match.page.area === area);
                    if (!found.length) return;
                    const heading = document.createElement('h3'); heading.className = 'search-area';
                    heading.textContent = area; results.append(heading);
                    found.forEach(({page}) => {
                        const link = document.createElement('a'); link.className = 'search-result'; link.href = siteUrl(page.url);
                        const title = document.createElement('strong'); title.textContent = page.title;
                        const section = document.createElement('span'); section.textContent = page.section;
                        const excerpt = document.createElement('p'); excerpt.textContent = page.excerpt + '…';
                        link.append(title, section, excerpt); results.append(link);
                    });
                });
            }
            container.addEventListener('keydown', event => {
                if (event.key !== 'ArrowDown' && event.key !== 'ArrowUp') return;
                const links = Array.from(results.querySelectorAll('.search-result'));
                if (!links.length) return;
                event.preventDefault();
                const step = event.key === 'ArrowDown' ? 1 : -1;
                const at = links.indexOf(document.activeElement);
                const next = at + step;
                if (next < 0) input.focus(); else links[Math.min(next, links.length - 1)].focus();
            });
            function open() {
                if (!dialog.open) dialog.showModal();
                input.focus(); loadIndex().catch(() => {});
            }
            function close() {dialog.close(); input.value = ''; hint('Type at least two characters to search.'); trigger.focus();}
            trigger.addEventListener('click', open);
            container.querySelector('#search-close').addEventListener('click', close);
            input.addEventListener('input', search);
            dialog.addEventListener('click', event => {if (event.target === dialog) close();});
            document.addEventListener('keydown', event => {
                if (event.key === 'Escape' && dialog.open) {
                    event.preventDefault(); close();
                }
                if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
                    event.preventDefault(); if (dialog.open) close(); else open();
                }
            });
        } catch (error) {
            initialized = false;
            trigger.addEventListener('click', () => {window.location.href = siteUrl('/docs.html');}, {once: true});
            console.error(error);
        }
    }
    document.addEventListener('flaxon:header-ready', initialize);
    if (document.getElementById('search-trigger')) initialize();
}());
