const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const serviceWorkerSource = fs.readFileSync(
  path.join(__dirname, "..", "service-worker.js"),
  "utf8"
);

function createServiceWorker({ cacheNames = [], cachedResponse, fetchImpl } = {}) {
  const listeners = new Map();
  const deletedCaches = [];
  const matchRequests = [];
  const currentCache = {
    match(request) {
      matchRequests.push(request);
      return Promise.resolve(cachedResponse);
    }
  };
  const self = {
    addEventListener(name, listener) {
      listeners.set(name, listener);
    },
    skipWaiting() {
      return Promise.resolve();
    },
    clients: {
      claim() {
        return Promise.resolve();
      }
    }
  };
  const caches = {
    open() {
      return Promise.resolve(currentCache);
    },
    keys() {
      return Promise.resolve(cacheNames);
    },
    delete(name) {
      deletedCaches.push(name);
      return Promise.resolve(true);
    }
  };

  vm.runInNewContext(serviceWorkerSource, {
    self,
    caches,
    fetch: fetchImpl || (() => Promise.reject(new Error("offline"))),
    Response
  });

  return { listeners, deletedCaches, matchRequests };
}

test("activation removes old HEM caches but preserves caches owned by other apps", async () => {
  const worker = createServiceWorker({
    cacheNames: ["hem-cache-v0", "hem-cache-v1", "another-app-cache"]
  });
  let activation;

  worker.listeners.get("activate")({
    waitUntil(promise) {
      activation = promise;
    }
  });
  await activation;

  assert.deepEqual(worker.deletedCaches, ["hem-cache-v0"]);
});

test("offline GET returns a response from the HEM cache", async () => {
  const cachedResponse = new Response("cached app shell");
  const worker = createServiceWorker({ cachedResponse });
  let responsePromise;

  worker.listeners.get("fetch")({
    request: { method: "GET", url: "https://example.test/HEM/" },
    respondWith(promise) {
      responsePromise = promise;
    }
  });

  assert.equal(await responsePromise, cachedResponse);
  assert.equal(worker.matchRequests.length, 1);
});

test("online GET returns the network response", async () => {
  const networkResponse = new Response("network app shell");
  const worker = createServiceWorker({
    fetchImpl: () => Promise.resolve(networkResponse)
  });
  let responsePromise;

  worker.listeners.get("fetch")({
    request: { method: "GET", url: "https://example.test/HEM/" },
    respondWith(promise) {
      responsePromise = promise;
    }
  });

  assert.equal(await responsePromise, networkResponse);
  assert.equal(worker.matchRequests.length, 0);
});

test("offline GET without a cached response returns an explicit 503", async () => {
  const worker = createServiceWorker();
  let responsePromise;

  worker.listeners.get("fetch")({
    request: { method: "GET", url: "https://example.test/HEM/missing.js" },
    respondWith(promise) {
      responsePromise = promise;
    }
  });

  const response = await responsePromise;
  assert.equal(response.status, 503);
  assert.equal(await response.text(), "Resource unavailable offline");
});

test("non-GET requests are not intercepted", () => {
  const worker = createServiceWorker();
  let intercepted = false;

  worker.listeners.get("fetch")({
    request: { method: "POST" },
    respondWith() {
      intercepted = true;
    }
  });

  assert.equal(intercepted, false);
});
