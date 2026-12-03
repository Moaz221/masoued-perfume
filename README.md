# Masoued Perfume store

A single-page store (`index.html`) with a cinematic hero, a product grid, a cart, checkout and a hidden admin screen.

## Files

- `index.html`: the built page. Open it in a browser, or publish it as is. The logo is embedded.
- `src.html`: the source. The logo is written as `__LOGO__` and replaced with the logo as a data URI at build time.
- `logo.webp`: the logo used in the build.

## Admin screen (demo)

1. Open the site and add `#admin` to the end of the address, for example `index.html#admin`.
2. Enter the demo PIN: **1234**.
3. In the admin you can:
   - see every order (customer name, phone, address, items, total, date, status);
   - change an order's status: new, confirmed, shipped, delivered, cancelled;
   - search and filter orders, open an order's details, see totals and counts, and delete orders;
   - add products and edit their prices.
4. The Arabic (RTL) layout is the default. The English toggle is in the header.

## Important: this is a one-browser demo

Orders and products are saved in the browser's localStorage (keys `mp_orders` and `mp_products`). That means:

- An order placed on a phone is **not** visible in the admin on a computer.
- Clearing the browser data deletes the orders.
- The PIN is a demo PIN shown in the page. It is not real security.

Real cross-device orders need a backend. The next step is Firebase or Supabase:

- Save orders to a database table (or Firestore collection) instead of localStorage.
- Protect the admin with real sign-in, not a shared PIN.
- Keep the same order shape: `{id, name, phone, address, notes, items, total, date, status}`.

## Editing

- Change the design or content in `src.html`.
- Rebuild `index.html` by replacing `__LOGO__` with `data:image/webp;base64,` followed by the base64 of `logo.webp`.
- The Google Fonts link (Cairo for Arabic and text, Playfair Display for English headings) must stay in the head of the built page.
