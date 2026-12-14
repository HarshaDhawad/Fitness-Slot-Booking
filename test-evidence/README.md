# End-to-end browser evidence

PNG files in this directory are real screenshots captured by Playwright running Chromium against the React frontend and Django API in an isolated GitHub Actions runner. They are not mockups or generated illustrations.

The E2E workflow seeds a temporary SQLite database with disposable demo sessions, starts both services on the runner, exercises browser and API flows, and uploads the screenshots as a downloadable workflow artifact.

Expected captures:
- `01-desktop-home.png` — desktop landing page and booking interface.
- `02-booking-and-waitlist.png` — successful reservation followed by a waitlist response.
- `03-booking-details.png` — booking lookup by class ID.
- `04-waitlist-promotion.png` — waitlisted member promoted after cancellation.
- `05-cancellation-window.png` — cancellation blocked inside the 30-minute window.
- `06-mobile-home.png` — narrow mobile layout.

No production services, credentials, or customer data are used.
