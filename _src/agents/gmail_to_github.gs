/**
 * DoniaNova — Gmail → GitHub bridge (Google Apps Script).
 * Every day it looks for new AliExpress Affiliate Program newsletters and sends their text
 * to the "Campaign agent" GitHub Action, which updates promos.json on the site.
 *
 * Setup (once): Project Settings → Script properties → add GITHUB_TOKEN = your fine-grained token
 * (repository Donia-Labstech/donianova only; permission "Contents: Read and write").
 * Then run setup() once and accept the permissions.
 */
var REPO = 'Donia-Labstech/donianova';
var QUERY = 'from:affiliate@notice.aliexpress.com newer_than:4d -label:dn-sent';

function setup() {
  ScriptApp.getProjectTriggers().forEach(function (t) { ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('checkNewsletters').timeBased().everyDays(1).atHour(9).create();
  checkNewsletters();
}

function checkNewsletters() {
  var token = PropertiesService.getScriptProperties().getProperty('GITHUB_TOKEN');
  if (!token) throw new Error('Add GITHUB_TOKEN in Project Settings → Script properties');
  var label = GmailApp.getUserLabelByName('dn-sent') || GmailApp.createLabel('dn-sent');
  GmailApp.search(QUERY, 0, 5).forEach(function (thread) {
    var m = thread.getMessages().pop();
    var text = m.getPlainBody().replace(/https?:\/\/\S+/g, '').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n');
    var res = UrlFetchApp.fetch('https://api.github.com/repos/' + REPO + '/dispatches', {
      method: 'post', contentType: 'application/json', muteHttpExceptions: true,
      headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json' },
      payload: JSON.stringify({ event_type: 'promo-email', client_payload: {
        subject: m.getSubject(), date: m.getDate().toISOString(), text: text.slice(0, 60000) } })
    });
    if (res.getResponseCode() === 204) thread.addLabel(label);   // sent: never send it twice
    else Logger.log('GitHub error ' + res.getResponseCode() + ': ' + res.getContentText());
  });
}
