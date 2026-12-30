# Masoud Perfume store

A single-page store (`index.html`) with a hero, a product grid, a cart, checkout and an admin screen at `#admin`.

## Files

- `index.html`: the built page. Open it in a browser, or publish it as is. The logo is embedded.
- `src.html`: the source. The logo is written as `__LOGO__` and replaced with the logo as a data URI at build time.
- `assets/`: photos, the logo (`logo.webp`), and the favicon and touch icons (`favicon-32.png`, `apple-touch-icon.png`). `favicon.ico` sits in the root.

## Admin screen

1. Add `#admin` to the end of the page address, for example `index.html#admin`.
2. Enter the admin PIN.
3. In the admin you can see orders, change an order's status, search and filter orders, add products, and edit prices and stock.

The PIN check runs in the browser. It is not real security, so do not rely on it to protect customer data.

## Important: orders, prices and stock are saved per browser

- Orders, product prices and stock are saved in the browser's localStorage (keys `mp_orders` and `mp_products`).
- An order placed on one phone does not show in the admin on another device or browser.
- Price and stock edits in the admin also stay on that browser only.
- Clearing the browser data deletes the orders and the edits.

Shared orders across devices need a server-side store with real sign-in for the admin. Until then, the owner's WhatsApp number can be set in the `OWNER_WHATSAPP` constant (digits only, with the country code). While it is empty, the "send order on WhatsApp" button stays hidden.

## Sound

Site sound is off by default. The header button turns it on or off, and the choice is remembered in the browser (key `mp_sound`).

## Editing

- Change the design or content in `src.html`.
- Rebuild `index.html` by replacing `__LOGO__` with `data:image/webp;base64,` followed by the base64 of `assets/logo.webp`.
- Keep the Google Fonts link (Cairo for Arabic and text, Playfair Display for English headings) in the head of the built page.
