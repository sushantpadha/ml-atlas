import { strict as assert } from "node:assert";
import { test } from "node:test";
import {
  isChapterStatus,
  requiredReviewVerdict,
  reviewMatchesStatus,
  statusHasText,
  statusInfo,
  statusOrder,
} from "../src/core/workflow";

test("statusOrder defines the eight workflow statuses in order", () => {
  assert.deepEqual(statusOrder, [
    "planned",
    "researched",
    "drafted",
    "checked",
    "connected",
    "reviewed",
    "published",
    "done",
  ]);
});

test("statusInfo provides concise viewer labels and summaries for every status", () => {
  assert.deepEqual(Object.keys(statusInfo), [...statusOrder]);
  for (const status of statusOrder) {
    const info = statusInfo[status];
    assert.ok(info.label.trim().length > 0, `${status} missing label`);
    assert.ok(info.summary.trim().length > 0, `${status} missing summary`);
  }
  assert.match(statusInfo.published.summary, /included in the book/i);
  assert.match(statusInfo.published.summary, /owner sign-off/i);
  assert.match(statusInfo.done.summary, /owner approved/i);
});

test("isChapterStatus accepts only known workflow statuses", () => {
  for (const status of statusOrder) assert.equal(isChapterStatus(status), true);
  for (const bad of ["", "draft", "PLANNED", "approved", "checked "])
    assert.equal(isChapterStatus(bad), false);
});

test("only planned and researched lack chapter text", () => {
  assert.equal(statusHasText("planned"), false);
  assert.equal(statusHasText("researched"), false);
  for (const status of [
    "drafted",
    "checked",
    "connected",
    "reviewed",
    "published",
    "done",
  ] as const) {
    assert.equal(statusHasText(status), true, status);
  }
});

test("requiredReviewVerdict maps checked/connected to CHECKED and reviewed/published/done to PASS", () => {
  assert.equal(requiredReviewVerdict("planned"), undefined);
  assert.equal(requiredReviewVerdict("researched"), undefined);
  assert.equal(requiredReviewVerdict("drafted"), undefined);
  assert.equal(requiredReviewVerdict("checked"), "CHECKED");
  assert.equal(requiredReviewVerdict("connected"), "CHECKED");
  assert.equal(requiredReviewVerdict("reviewed"), "PASS");
  assert.equal(requiredReviewVerdict("published"), "PASS");
  assert.equal(requiredReviewVerdict("done"), "PASS");
});

test("reviewMatchesStatus enforces verdict prefixes per status", () => {
  for (const status of ["planned", "researched", "drafted"] as const) {
    assert.equal(reviewMatchesStatus(status, ""), true);
    assert.equal(reviewMatchesStatus(status, "FAIL"), true);
  }
  for (const status of ["checked", "connected"] as const) {
    assert.equal(reviewMatchesStatus(status, "CHECKED"), true);
    assert.equal(reviewMatchesStatus(status, "CHECKED: verified\n"), true);
    assert.equal(reviewMatchesStatus(status, "CHECKED. notes"), true);
    assert.equal(reviewMatchesStatus(status, "PASS"), false);
    assert.equal(reviewMatchesStatus(status, "FAIL"), false);
    assert.equal(reviewMatchesStatus(status, "CHECKEDOUT"), false);
    assert.equal(reviewMatchesStatus(status, "# Header\nCHECKED"), false);
    assert.equal(reviewMatchesStatus(status, ""), false);
  }
  for (const status of ["reviewed", "published", "done"] as const) {
    assert.equal(reviewMatchesStatus(status, "PASS"), true);
    assert.equal(reviewMatchesStatus(status, "PASS: clean\n"), true);
    assert.equal(reviewMatchesStatus(status, "PASS. notes"), true);
    assert.equal(reviewMatchesStatus(status, "CHECKED"), false);
    assert.equal(reviewMatchesStatus(status, "FAIL"), false);
    assert.equal(reviewMatchesStatus(status, "PASSED"), false);
    assert.equal(reviewMatchesStatus(status, "# Header\nPASS"), false);
    assert.equal(reviewMatchesStatus(status, ""), false);
  }
});
