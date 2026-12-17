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
