const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const html = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
const appScript = scripts.at(-1)?.[1];

assert.ok(appScript, "app script should exist in index.html");

function createApp(initialPersonnel = []) {
  const storage = new Map([
    ["hem_tasks", "[]"],
    ["hem_personnel", JSON.stringify(initialPersonnel)]
  ]);
  const alerts = [];
  const elements = new Map();
  const getElement = (id) => {
    if(!elements.has(id)) {
      elements.set(id, {
        hidden:id === "personCancelButton",
        value:"",
        textContent:"",
        innerHTML:""
      });
    }
    return elements.get(id);
  };
  const document = {
    getElementById:id => getElement(id),
    querySelectorAll:() => []
  };
  const localStorage = {
    getItem:key => storage.get(key) ?? null,
    setItem:(key,value) => storage.set(key,String(value))
  };
  const context = {document,localStorage,alert:message => alerts.push(message)};

  vm.runInNewContext(appScript, context);

  return {context,elements,storage,alerts};
}

function renderedPersonnelNames(elements) {
  const rows = elements.get("personRows").innerHTML;
  return [...rows.matchAll(/<tr>\s*<td>(.*?)<\/td>/g)].map(([,name]) => name);
}

test("the existing add-personnel action still creates a basic record", () => {
  const {context,storage} = createApp();

  context.showPage("Personnel");
  context.document.getElementById("personName").value = "Mai";
  context.document.getElementById("personPosition").value = "Manager";
  context.addPerson();

  assert.deepEqual(JSON.parse(storage.get("hem_personnel")), [
    {name:"Mai",position:"Manager"}
  ]);
});

test("editing personnel updates existing fields without discarding other stored properties", () => {
  const {context,elements,storage} = createApp([
    {name:"Linh",position:"Accountant",employeeCode:"HEM-42",customField:"keep"}
  ]);

  context.showPage("Personnel");
  context.editPerson(0);

  assert.equal(elements.get("personName").value, "Linh");
  assert.equal(elements.get("personPosition").value, "Accountant");
  assert.equal(elements.get("personSubmitButton").textContent, "Update Personnel");

  elements.get("personName").value = "Linh Nguyen";
  elements.get("personPosition").value = "Senior Accountant";
  context.savePerson();

  const saved = JSON.parse(storage.get("hem_personnel"));
  assert.equal(saved.length, 1);
  assert.deepEqual(JSON.parse(JSON.stringify(saved[0])), {
    name:"Linh Nguyen",
    position:"Senior Accountant",
    employeeCode:"HEM-42",
    customField:"keep"
  });
});

test("an empty name does not update the existing personnel record", () => {
  const {context,elements,storage,alerts} = createApp([
    {name:"Linh",position:"Accountant"}
  ]);

  context.showPage("Personnel");
  context.editPerson(0);
  elements.get("personName").value = " ";
  context.savePerson();

  assert.deepEqual(JSON.parse(storage.get("hem_personnel")), [
    {name:"Linh",position:"Accountant"}
  ]);
  assert.equal(alerts.length, 1);
  assert.equal(elements.get("personSubmitButton").textContent, "Update Personnel");
});

test("an unsaved edit survives menu navigation and can be cancelled without writing", () => {
  const {context,elements,storage} = createApp([
    {name:"Linh",position:"Accountant"}
  ]);

  context.showPage("Personnel");
  context.editPerson(0);
  elements.get("personName").value = "Draft Name";
  elements.get("personPosition").value = "Draft Position";
  context.showPage("Personnel");
  assert.equal(elements.get("personName").value, "Draft Name");
  assert.equal(elements.get("personPosition").value, "Draft Position");

  context.showPage("Tasks");
  context.showPage("Personnel");

  assert.equal(elements.get("personName").value, "Draft Name");
  assert.equal(elements.get("personPosition").value, "Draft Position");
  assert.deepEqual(JSON.parse(storage.get("hem_personnel")), [
    {name:"Linh",position:"Accountant"}
  ]);

  context.cancelPersonEdit();
  assert.equal(elements.get("personSubmitButton").textContent, "Add Personnel");
  assert.equal(elements.get("personCancelButton").hidden, true);
  assert.deepEqual(JSON.parse(storage.get("hem_personnel")), [
    {name:"Linh",position:"Accountant"}
  ]);
});

test("personnel search matches names case-insensitively while typing", () => {
  const {context,elements} = createApp([
    {name:"Linh Nguyen",position:"Accountant"},
    {name:"Mai Tran",position:"Engineer"}
  ]);

  assert.match(html, /id="personnelSearch"[^>]*oninput="searchPersonnel\(this\.value\)"/);
  context.showPage("Personnel");
  elements.get("personnelSearch").value = "lINh";
  context.searchPersonnel(elements.get("personnelSearch").value);

  const rows = elements.get("personRows").innerHTML;
  assert.match(rows, /Linh Nguyen/);
  assert.doesNotMatch(rows, /Mai Tran/);
  assert.equal(elements.get("clearPersonnelSearchButton").hidden, false);
});

test("personnel search matches position and reports no results", () => {
  const {context,elements} = createApp([
    {name:"Linh Nguyen",position:"Accountant"},
    {name:"Mai Tran",position:"Engineer"}
  ]);

  context.showPage("Personnel");
  context.searchPersonnel("ENGINEER");
  assert.match(elements.get("personRows").innerHTML, /Mai Tran/);
  assert.doesNotMatch(elements.get("personRows").innerHTML, /Linh Nguyen/);

  context.searchPersonnel("Doctor");
  assert.match(elements.get("personRows").innerHTML, /No personnel match your search/);

  const emptyApp = createApp();
  emptyApp.context.showPage("Personnel");
  emptyApp.context.searchPersonnel("Doctor");
  assert.match(emptyApp.elements.get("personRows").innerHTML, /No personnel match your search/);
});

test("clearing personnel search restores all rows without changing localStorage", () => {
  const {context,elements,storage} = createApp([
    {name:"Linh Nguyen",position:"Accountant"},
    {name:"Mai Tran",position:"Engineer"}
  ]);

  context.showPage("Personnel");
  const originalStorage = [...storage.entries()];
  context.searchPersonnel("Linh");
  assert.doesNotMatch(elements.get("personRows").innerHTML, /Mai Tran/);

  context.clearPersonnelSearch();

  assert.match(elements.get("personRows").innerHTML, /Linh Nguyen/);
  assert.match(elements.get("personRows").innerHTML, /Mai Tran/);
  assert.equal(elements.get("personnelSearch").value, "");
  assert.equal(elements.get("clearPersonnelSearchButton").hidden, true);
  assert.deepEqual([...storage.entries()], originalStorage);
});

test("search remains compatible with adding and editing personnel", () => {
  const {context,elements,storage} = createApp([
    {name:"Mai Tran",position:"Accountant"},
    {name:"Linh Nguyen",position:"Accountant"}
  ]);

  context.showPage("Personnel");
  context.searchPersonnel("Linh");
  context.document.getElementById("personName").value = "Linh Tran";
  context.document.getElementById("personPosition").value = "Engineer";
  context.addPerson();
  assert.doesNotMatch(elements.get("personRows").innerHTML, /Mai Tran/);
  assert.match(elements.get("personRows").innerHTML, /Linh Nguyen/);
  assert.match(elements.get("personRows").innerHTML, /Linh Tran/);

  context.editPerson(1);
  elements.get("personName").value = "Mai Nguyen";
  context.savePerson();

  assert.doesNotMatch(elements.get("personRows").innerHTML, /Mai Nguyen/);
  assert.doesNotMatch(elements.get("personRows").innerHTML, /Linh Nguyen/);
  assert.match(elements.get("personRows").innerHTML, /Linh Tran/);
  assert.deepEqual(JSON.parse(storage.get("hem_personnel")), [
    {name:"Mai Tran",position:"Accountant"},
    {name:"Mai Nguyen",position:"Accountant"},
    {name:"Linh Tran",position:"Engineer"}
  ]);
});

test("personnel sort defaults to original order and supports all case-insensitive modes", () => {
  const {context,elements} = createApp([
    {name:"zara",position:"Manager"},
    {name:"Alice",position:"zoologist"},
    {name:"mike",position:"Accountant"},
    {name:"Bob",position:"analyst"}
  ]);

  assert.match(html, /onchange="setPersonnelSort\(this\.value\)"/);
  context.showPage("Personnel");
  assert.equal(elements.get("personnelSort").value, "original");
  assert.deepEqual(renderedPersonnelNames(elements), ["zara","Alice","mike","Bob"]);

  context.setPersonnelSort("name-asc");
  assert.deepEqual(renderedPersonnelNames(elements), ["Alice","Bob","mike","zara"]);
  context.setPersonnelSort("name-desc");
  assert.deepEqual(renderedPersonnelNames(elements), ["zara","mike","Bob","Alice"]);

  context.setPersonnelSort("position-asc");
  assert.deepEqual(renderedPersonnelNames(elements), ["mike","Bob","zara","Alice"]);
  context.setPersonnelSort("position-desc");
  assert.deepEqual(renderedPersonnelNames(elements), ["Alice","zara","Bob","mike"]);
});

test("sorting combines with search and switching back restores original order without storage writes", () => {
  const {context,elements,storage} = createApp([
    {name:"Zara",position:"Ops"},
    {name:"Linh",position:"Engineer"},
    {name:"Mai",position:"Accountant"},
    {name:"An",position:"Engineering"}
  ]);

  context.showPage("Personnel");
  const originalStorage = [...storage.entries()];
  context.searchPersonnel("engineer");
  context.setPersonnelSort("name-asc");
  assert.deepEqual(renderedPersonnelNames(elements), ["An","Linh"]);

  context.setPersonnelSort("position-desc");
  assert.deepEqual(renderedPersonnelNames(elements), ["An","Linh"]);
  context.setPersonnelSort("original");
  assert.deepEqual(renderedPersonnelNames(elements), ["Linh","An"]);
  assert.deepEqual([...storage.entries()], originalStorage);

  context.clearPersonnelSearch();
  assert.deepEqual(renderedPersonnelNames(elements), ["Zara","Linh","Mai","An"]);
  assert.deepEqual([...storage.entries()], originalStorage);
});

test("sorting remains active and correctly indexed through personnel edits and adds", () => {
  const {context,elements,storage} = createApp([
    {name:"Zoe",position:"Ops"},
    {name:"Beta",position:"HR"}
  ]);

  context.showPage("Personnel");
  context.setPersonnelSort("name-asc");
  assert.deepEqual(renderedPersonnelNames(elements), ["Beta","Zoe"]);

  context.editPerson(1);
  elements.get("personName").value = "Charlie";
  context.savePerson();
  assert.deepEqual(renderedPersonnelNames(elements), ["Charlie","Zoe"]);

  context.document.getElementById("personName").value = "Alpha";
  context.document.getElementById("personPosition").value = "Finance";
  context.addPerson();
  assert.deepEqual(renderedPersonnelNames(elements), ["Alpha","Charlie","Zoe"]);
  assert.deepEqual(JSON.parse(storage.get("hem_personnel")), [
    {name:"Zoe",position:"Ops"},
    {name:"Charlie",position:"HR"},
    {name:"Alpha",position:"Finance"}
  ]);
});
