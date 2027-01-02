// Questions worded differently from the entries. Run: node tests/ask_test.js
const path = require('path');
const {createIndex} = require('../assets/js/ask-engine.js');
const search = createIndex(require(path.join(__dirname, '../data/ask/answers.json')));

const questions = `
how can i install this on my laptop|05-install
which python do i need to run it|05-install
powershell will not let me activate|05-install
it says no module named flaxon|05-install
how to write my first endpoint|06-first-route
how do i launch the development server|06-first-route
the port is already in use|06-first-route
get an id out of the url|07-parameters
reading ?page=2 from the address|07-parameters
send back a 201 status|08-responses
how to show a not found message|08-responses
validate the data a user sends|09-validation
why am i getting 422|09-validation
where are the swagger docs|10-api-docs
start a brand new project|11-new-project
where should secrets go|12-settings
add a table to the database|13-models
apply migrations|13-models
error no such table|13-models
save a record to the db|14-crud
relate tasks to projects|15-relationships
render an html template|16-templates
reading data from a submitted form|17-forms
creating a teloce component|18-components
handle a button click in a component|19-state-events
calling the api from my page with fetch|20-call-api
add a second page with navigation|21-pages
how to let people sign in|22-accounts
storing passwords safely|22-accounts
stop users seeing each others tasks|23-permissions
create an administrator account|24-admin-setup
add filters to the admin list|25-admin-resources
admin bulk action|26-admin-actions
dashboard crashes with created_at|26-admin-actions
manage blog posts with the cms|27-cms
split the app into blueprints|28-modules
run some code for each request with middleware|29-middleware-errors
uploading a file|30-uploads-email
send an email|30-uploads-email
run a job in the background|31-background-tasks
run something every hour|31-background-tasks
ctrl+c will not stop my server|31-background-tasks
realtime updates with websockets|32-websockets
writing unit tests with pytest|33-testing
how to debug a traceback|34-debugging
turn off debug before going live|35-security
host my app in production|36-deploy
use claude with my project|ai.html
i only want a backend like fastapi|api-01-choose
instll flaxon|05-install
websokcet chat|32-websockets
migratons not applied|13-models
`.trim().split('\n').map(line => line.split('|'));

const unrelated = ['best pizza recipe', 'who won the football game', 'how do I train a neural network',
    'weather in Kingston tomorrow', 'buy cheap phones', 'kubernetes helm chart tutorial', 'how to tie a tie'];

const misses = questions.filter(([q, page]) => !search(q).some(m => m.entry.url.includes(page)));
const wrong = unrelated.filter(q => search(q).length);
console.log(`${questions.length - misses.length}/${questions.length} found in top 3; ${unrelated.length - wrong.length}/${unrelated.length} unrelated refused`);
misses.forEach(([q, page]) => console.log('MISS', q, '->', page, '| got', search(q).map(m => m.entry.url.split('/').pop())));
wrong.forEach(q => console.log('SHOULD REFUSE', q, search(q)[0].entry.q[0], search(q)[0].score.toFixed(2)));
process.exit(misses.length > questions.length * 0.1 || wrong.length ? 1 : 0);
