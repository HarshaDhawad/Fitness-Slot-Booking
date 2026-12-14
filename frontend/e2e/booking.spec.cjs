const { test, expect } = require("@playwright/test");
const fs = require("node:fs");
const path = require("node:path");

const API = "http://127.0.0.1:8000";
const evidenceDir = path.resolve(__dirname, "../../test-evidence/e2e");

async function screenshot(page, filename) {
  fs.mkdirSync(evidenceDir, { recursive: true });
  await page.screenshot({
    path: path.join(evidenceDir, filename),
    fullPage: true,
    animations: "disabled"
  });
}

async function sessions(request) {
  const response = await request.get(`${API}/api/list/?page_size=100`);
  expect(response.ok()).toBeTruthy();
  const payload = await response.json();
  return payload.results || payload;
}

async function bookings(request, classId) {
  const response = await request.get(`${API}/api/booking-details/?class_id=${classId}`);
  expect(response.ok()).toBeTruthy();
  return response.json();
}

function kolkataDate(isoDate) {
  const parts = new Intl.DateTimeFormat("en-GB", {
    timeZone: "Asia/Kolkata",
    year: "numeric",
    month: "2-digit",
    day: "2-digit"
  }).formatToParts(new Date(isoDate));
  const part = (type) => parts.find((item) => item.type === type).value;
  return `${part("year")}-${part("month")}-${part("day")}`;
}

test("desktop: reserve, queue, look up, filter, cancel and promote the next member", async ({ page, request }) => {
  await page.setViewportSize({ width: 1440, height: 1100 });
  await page.goto("/");
  await expect(page.getByRole("heading", { name: /a stronger routine starts here/i })).toBeVisible();
  await expect(page.getByRole("heading", { name: "Book a class" })).toBeVisible();
  await expect(page.getByRole("heading", { name: "Your bookings" })).toBeVisible();
  await expect(page.getByRole("heading", { name: "Cancel a booking" })).toBeVisible();
  await expect(page.getByLabel("Choose a class")).toBeEnabled();
  await screenshot(page, "01-desktop-home.png");

  const yoga = (await sessions(request)).find((session) =>
    session.class_type === "Yoga" &&
    session.capacity === 1 &&
    new Date(session.date).getTime() - Date.now() > 60 * 60 * 1000
  );
  expect(yoga, "Expected a future Yoga session with capacity one").toBeTruthy();

  await page.getByLabel("Your name").fill("E2E Primary Member");
  await page.getByLabel("Choose a class").selectOption(String(yoga.id));
  await page.getByRole("button", { name: /reserve my place/i }).click();
  await expect(page.locator("#book").getByRole("status")).toContainText("Booking confirmed.");

  await page.getByLabel("Your name").fill("E2E Waitlist Member");
  await page.getByLabel("Choose a class").selectOption(String(yoga.id));
  await page.getByRole("button", { name: /reserve my place/i }).click();
  await expect(page.locator("#book").getByRole("status")).toContainText("Waitlist position: 1");
  await screenshot(page, "02-booking-and-waitlist.png");

  let records = await bookings(request, yoga.id);
  expect(records).toHaveLength(1);
  expect(records[0].name).toBe("E2E Primary Member");
  const bookingId = records[0].id;

  await page.getByLabel("Class ID").fill(String(yoga.id));
  await page.getByRole("button", { name: "Find bookings" }).click();
  await expect(page.locator(".booking")).toHaveCount(1);
  await expect(page.locator(".booking").first()).toContainText("E2E Primary Member");
  await screenshot(page, "03-booking-details.png");

  await page.getByLabel("Class ID").fill("");
  await page.getByLabel("Class date").fill(kolkataDate(yoga.date));
  await page.getByRole("button", { name: "Find bookings" }).click();
  await expect(page.locator(".booking")).toHaveCount(1);
  await expect(page.locator(".booking").first()).toContainText("E2E Primary Member");
  await screenshot(page, "04-filter-by-date.png");

  await page.getByLabel("Booking ID").fill(String(bookingId));
  await page.getByRole("button", { name: "Cancel reservation" }).click();
  await expect(page.locator("#cancel").getByRole("status"))
    .toContainText("Booking cancelled and the next waitlisted person was promoted.");
  await screenshot(page, "05-cancellation-confirmed.png");

  records = await bookings(request, yoga.id);
  expect(records).toHaveLength(1);
  expect(records[0].name).toBe("E2E Waitlist Member");
  const updated = (await sessions(request)).find((session) => session.id === yoga.id);
  expect(updated.booked_slots).toBe(1);
  expect(updated.waiting_list).toEqual([]);

  await page.getByLabel("Class ID").fill(String(yoga.id));
  await page.getByRole("button", { name: "Find bookings" }).click();
  await expect(page.locator(".booking")).toContainText("E2E Waitlist Member");
  await screenshot(page, "06-waitlist-promotion.png");
});

test("near-start cancellation is rejected in the UI", async ({ page, request }) => {
  await page.goto("/");
  const soon = (await sessions(request)).find((session) => {
    const remaining = new Date(session.date).getTime() - Date.now();
    return session.class_type === "Yoga" && remaining > 0 && remaining <= 30 * 60 * 1000;
  });
  expect(soon, "Expected a Yoga session starting within 30 minutes").toBeTruthy();

  await page.getByLabel("Your name").fill("E2E Near Start Member");
  await page.getByLabel("Choose a class").selectOption(String(soon.id));
  await page.getByRole("button", { name: /reserve my place/i }).click();
  await expect(page.locator("#book").getByRole("status")).toContainText("Booking confirmed.");

  const records = await bookings(request, soon.id);
  expect(records).toHaveLength(1);
  await page.getByLabel("Booking ID").fill(String(records[0].id));
  await page.getByRole("button", { name: "Cancel reservation" }).click();
  await expect(page.locator("#cancel").getByRole("status"))
    .toContainText("Bookings cannot be cancelled within 30 minutes of class start.");
  await screenshot(page, "07-cancellation-window.png");
});

test("mobile: single-column layout renders at 390px", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/");
  await expect(page.getByRole("heading", { name: /a stronger routine starts here/i })).toBeVisible();
  await expect(page.getByLabel("Choose a class")).toBeEnabled();
  const columns = await page.locator(".grid").evaluate((element) =>
    getComputedStyle(element).gridTemplateColumns.split(" ").length
  );
  expect(columns).toBe(1);
  await screenshot(page, "08-mobile-home.png");
});

test("API rejects malformed filters and invalid booking/cancellation identifiers", async ({ request }) => {
  expect((await request.get(`${API}/api/list/?class_type=Pilates`)).status()).toBe(400);
  expect((await request.get(`${API}/api/list/?date=not-a-date`)).status()).toBe(400);
  expect((await request.post(`${API}/api/book/`, {
    data: { name: "Invalid ID", class_id: "bad" }
  })).status()).toBe(400);
  expect((await request.post(`${API}/api/book/`, {
    data: { name: " ", class_id: 1 }
  })).status()).toBe(400);
  expect((await request.post(`${API}/api/book/`, {
    data: { name: "Missing class", class_id: 999999 }
  })).status()).toBe(404);
  expect((await request.get(`${API}/api/booking-details/?class_id=invalid`)).status()).toBe(400);
  expect((await request.post(`${API}/api/cancel/`, {
    data: { booking_id: 999999 }
  })).status()).toBe(404);
});
