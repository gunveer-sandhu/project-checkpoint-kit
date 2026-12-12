// Offline contract checks against the standalone Checkpoint Drive skill folder.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";

assert.ok(process.argv[2], "Pass the path to the Checkpoint Drive skill folder.");
const companion = path.resolve(process.argv[2]);
const scripts = path.join(companion, "scripts");
const readiness = process.argv.includes("--readiness");
const { COLUMNS, HYBRID_HEADERS, planHybridIndex, resolveMemory, retrieveMemory } = await import(
  pathToFileURL(path.join(scripts, "resolve.mjs"))
);
const date = "2026-01-02T10:00:00Z";
const tabs = ["Decisions", "Facts", "Constraints", "Tasks", "Lessons", "Sessions", "Sources"];
const task = "pier kiosk";

test("the kit routes to guides shipped with the recommended companion", () => {
  const kit = new URL("../skills/project-checkpoint-kit/", import.meta.url);
  const readme = readFileSync(new URL("../README.md", import.meta.url), "utf8");
  assert.ok(readme.includes("checkpoint-drive/tree/v0.5.0/skills/checkpoint-drive"));
  const routes = [
    ["SKILL.md", ["migrate"]],
    ["references/storage.md", ["host-drive", "mcp", "sync", "hybrid", "archive"]],
    ["references/checkpoints.md", ["save", "sync"]],
  ];
  const storage = readFileSync(new URL("references/storage.md", kit), "utf8");
  assert.ok(storage.includes("references/readiness.md"));
  if (readiness) routes.push(["references/storage.md", ["readiness"]]);
  for (const [document, guides] of routes) {
    const instructions = readFileSync(new URL(document, kit), "utf8");
    for (const guide of guides) {
      const file = `references/${guide}.md`;
      assert.ok(instructions.includes(file), `${document} must reference ${file}`);
      assert.match(readFileSync(path.join(companion, file), "utf8"), /^# /);
    }
  }
});

function memory() {
  const tables = Object.fromEntries(tabs.map((tab) => [tab, [COLUMNS]]));
  tables.Decisions.push(
    ["D1", date, "project", "accepted", "Allow walk-ins.", "Trial"],
    ["D2", date, "project", "accepted", "Require reservations.", "Trial", "D1"],
    ["D3", date, "project", "proposed", "Allow walk-ins at the pier kiosk.", "Trial"],
  );
  tables.Tasks.push(["T1", date, "project", "in_progress", "Draft arrival notice.", "Trial"]);
  tables.Sessions.push(["S1", date, "project", "checkpoint", "Ready.", "Trial", "", "Draft T1."]);
  return tables;
}

// Each invocation runs in a fresh process with no inherited user cache or model settings.
function run(helper, args, data, env = {}) {
  const result = spawnSync(process.execPath, [path.join(scripts, helper), ...args], {
    input: JSON.stringify(data),
    encoding: "utf8",
    env,
  });
  assert.equal(result.status, 0, result.stderr || result.error?.message);
  return JSON.parse(result.stdout);
}

function checkBriefing(page) {
  assert.deepEqual(
    page.apply.map((r) => r.id),
    ["D2"],
  );
  assert.deepEqual(
    page.pending.map((r) => r.id),
    ["D3"],
  );
  assert.equal(page.open_tasks[0].id, "T1");
  assert.equal(page.checkpoint.next_action, "Draft T1.");
}

if (readiness) {
  test("readiness distinguishes search coverage, actual comparisons and a sync link", () => {
    const tables = memory();
    const check = (sync) => run("readiness.mjs", [], { tables, sync });
    const standard = check(null);
    assert.equal(standard.layout, "standard");
    assert.equal(standard.sync, "unlinked");
    assert.equal(standard.vectorSearch, "off");

    for (const [tab, header] of Object.entries(HYBRID_HEADERS)) tables[tab] = [header];
    tables.Entities.push(["E1", "Reception", task, "project"]);
    tables.Relationships.push(["E1", "governed_by", "D1"], ["E1", "governed_by", "D2"]);
    const plan = planHybridIndex(tables);
    Object.assign(tables, plan.finish(plan.pending.map(() => [1, ...Array(383).fill(0)])));
    tables.Decisions[2][4] = "Require advance reservations.";
    const report = check();
    assert.equal(report.sync, "unknown");
    assert.equal(report.graphLinks, 1);
    assert.equal(report.vectors.current, report.vectors.eligible - 1);
    assert.equal(report.model.status, "missing");
    assert.equal(report.vectorSearch, "model-unavailable");
    const page = run("hybrid.mjs", ["search"], { tables, task });
    assert.equal(page.retrieval.compared, 0);
    assert.equal(page.retrieval.graphLinks, 1);
    checkBriefing(page);
  });
}

test("seven-tab resume and graph lookup apply the same settled policy", () => {
  const tables = memory();
  checkBriefing(resolveMemory(tables, { task }));
  for (const [tab, header] of Object.entries(HYBRID_HEADERS)) tables[tab] = [header];
  tables.Entities.push(["E1", "Arrival display", task, "project"]);
  tables.Relationships.push(["E1", "governed_by", "D2"]);
  const page = run("hybrid.mjs", ["search"], { tables, task });
  checkBriefing(page);
  assert.equal(page.retrieval.mode, "graph+keywords");
  assert.deepEqual(page.retrieval.evidence.find((r) => r.id === "D2").paths, [
    "E1 -[governed_by]-> D2",
  ]);
});

test("vector matches cannot promote a proposal or hide a direct Sheet edit", () => {
  const tables = memory();
  for (const [tab, header] of Object.entries(HYBRID_HEADERS)) tables[tab] = [header];
  // Give the proposal the strongest possible match without downloading a model.
  const axis = (i) => Array.from({ length: 384 }, (_, j) => Number(i === j));
  const plan = planHybridIndex(tables);
  Object.assign(tables, plan.finish(plan.pending.map(({ id }) => axis(id === "D3" ? 0 : 1))));
  const query = { task, queryVector: axis(0) };
  const page = retrieveMemory(tables, query);
  assert.equal(page.retrieval.mode, "hybrid");
  checkBriefing(page);
  tables.Decisions[2][4] = "Require advance reservations.";
  const refreshed = retrieveMemory(tables, query);
  checkBriefing(refreshed);
  assert.equal(refreshed.apply[0].text, tables.Decisions[2][4]);
  assert.equal(refreshed.retrieval.unindexed, 1);
});

test("offline handoff survives restart and stays pending until simulated readback", (t) => {
  const directory = mkdtempSync(path.join(tmpdir(), "kit-drive-"));
  t.after(() => rmSync(directory, { recursive: true, force: true }));
  const account = "fictional-account",
    fileId = "fictional-sheet";
  const env = {
    CHECKPOINT_CACHE_DIR: directory,
    CHECKPOINT_ACCOUNT: account,
    CHECKPOINT_FILE_ID: fileId,
  };
  const tables = memory();
  const observe = (writer = true) =>
    run(
      "sync-cli.mjs",
      writer ? ["observe", "--writer"] : ["observe"],
      { account, fileId, tables, version: null, versionBefore: null, complete: true },
      env,
    );
  const resume = () => run("sync-cli.mjs", ["resume"], { task, hybrid: true }, env);
  assert.equal(observe().pending, 0);
  checkBriefing(resume());
  const cells = [
    "S2",
    "2026-01-03T10:00:00Z",
    "project",
    "checkpoint",
    "Draft complete.",
    "Trial",
    "",
    "Review T1.",
    "",
  ];
  const edit = { tab: "Sessions", cells };
  assert.equal(run("sync-cli.mjs", ["stage", "--writer"], edit, env).status, "pending");
  const local = resume();
  assert.equal(local.checkpoint.id, "S2");
  assert.equal(local.sync.pending, 1);
  if (readiness) {
    const status = run("sync-cli.mjs", ["readiness"], {}, env);
    assert.equal(status.cache, "available");
    assert.equal(status.sync, "pending");
    assert.equal(status.pending, 1);
    assert.equal(status.next, undefined);
    assert.equal(resume().sync.pending, 1);
  }
  const readOnly = observe(false);
  assert.equal(readOnly.pending, 1);
  assert.equal(readOnly.next, undefined);
  assert.deepEqual(observe().next, edit);
  tables.Sessions.push(cells);
  assert.equal(observe().pending, 0);
  assert.equal(observe().next, undefined);
  assert.equal(resume().checkpoint.next_action, "Review T1.");
});

test("an older handoff requires explicit archive lookup and leaves active work intact", () => {
  const tables = memory();
  const archive = [
    COLUMNS,
    [
      "S0",
      "2026-01-01T10:00:00Z",
      "project",
      "checkpoint",
      "Original plan.",
      "Trial",
      "",
      "Choose entry rules.",
    ],
  ];
  const query = { kind: "session", id: "S0" };
  assert.equal(run("archive-cli.mjs", ["recall"], { tables, query }).total, 0);
  const history = run("archive-cli.mjs", ["recall"], { tables, query, archive });
  assert.equal(history.records[0].next_action, "Choose entry rules.");
  checkBriefing(resolveMemory(tables, { task }));
});
