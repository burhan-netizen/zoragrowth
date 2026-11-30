// Zora Growth: save "Claim offer" leads to this Google Sheet.
// Paste into Extensions > Apps Script, then Deploy > New deployment > Web app
// (Execute as: Me, Who has access: Anyone). Copy the web app URL into SHEET_URL in scripts/content.py.
var HEADERS = ["Time", "Name", "Mobile", "Business type", "City", "Looking for", "Website now", "Start", "Page"];
function doPost(e) {
  var sh = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  if (sh.getLastRow() === 0) sh.appendRow(HEADERS);
  var p = e.parameter || {};
  sh.appendRow([new Date(), p.name, "'" + (p.phone || ""), p.type, p.city, p.goals, p.website, p.start, p.page]);
  return ContentService.createTextOutput("ok");
}
