# End-to-end browser evidence

PNG files in this directory are real screenshots captured by Playwright running Chromium against the React frontend and Django API in an isolated GitHub Actions runner. They are not mockups or generated illustrations.

The E2E workflow seeds a temporary SQLite database with disposable demo sessions, starts both services on the runner, exercises the browser and API flows, and uploads the screenshots plus Playwright report as a downloadable workflow artifact.

Expected captures:
- `01-desktop-home.png` — desktop landing page and class selector.
- `02-booking-and-waitlist.png` — successful reservation followed by a waitlist response.
- `03-booking-details.png` — booking lookup by class ID.
- `04-filter-by-date.png` — booking lookup by class date.
- `05-cancellation-confirmed.png` — successful cancellation and waitlist promotion message.
- `06-waitlist-promotion.png` — the waitlisted member shown as the active booking.
- `07-cancellation-window.png` — cancellation blocked within the 30-minute window.
- `08-mobile-home.png` — narrow mobile layout at a 390px viewport.

No production services, credentials, or customer data are used.
