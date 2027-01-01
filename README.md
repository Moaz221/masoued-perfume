# Masoud Perfume store

A single-page store (`index.html`) with a hero, a product grid, a cart, checkout and an admin screen at `#admin`.

## Files

- `index.html`: the built page that GitHub Pages serves.
- `src.html`: the source. Placeholders are filled at build time to make `index.html`:
  `__LOGO__` and the three `__PH_*__` photo slots become `assets/…` paths, and `<!--__STRIP_PRELOAD__-->`
  becomes the preload link for the phone strip image.
- `assets/`: photos, the logo (`logo.webp`), the favicon and touch icons (`favicon-32.png`,
  `apple-touch-icon.png`). `favicon.ico` sits in the root.

Rebuild after editing `src.html`:

```
python3 - <<'PY'
s = open('src.html', encoding='utf-8').read()
s = s.replace('<!--__STRIP_PRELOAD__-->', '<link rel="preload" as="image" href="assets/strip-spray-360.webp" media="(max-width:639px)">')
s = s.replace('__LOGO__', 'assets/logo.webp')
s = s.replace('__PH_GOLD__', 'assets/perfume-golden-smoke-woman.webp')
s = s.replace('__PH_SPRAY__', 'assets/perfume-spray-light-rays.webp')
s = s.replace('__PH_SSPRAY__', 'assets/strip-spray-360.webp')
open('index.html', 'w', encoding='utf-8').write(s)
PY
```

## Data: Supabase

Products, orders, accounts and the admin live in a Supabase project, not in the browser.
The page talks to it with `fetch` and the project's publishable key (`SB` at the top of the script in
`src.html`); the key is safe in the page because every table has row level security.

| Table | Who can read | Who can write |
| --- | --- | --- |
| `products` | everyone (active rows) | admins |
| `orders` | the customer who placed it, and admins | admins change the status; orders are created only through `place_order` |
| `profiles` | the account itself, and admins | the account itself |
| `admins` | the account itself | nobody through the API |
| `settings` | everyone | admins |

`place_order(name, phone, address, notes, items)` checks the stock, works out the prices from the
catalogue and takes the stock in one transaction, then returns the order code. The browser never sends a
price, so a tampered page cannot change what an order costs. Cancelling an order puts its stock back
(trigger on `orders`).

### Shop settings

`settings` holds `owner_whatsapp` (digits only, with the country code; empty hides the "send the order on
WhatsApp" button) and `free_ship` (the order total that ships free). Change them in the Supabase table
editor; the page reads them on load.

## Admin screen

1. Open `#admin` at the end of the address.
2. Sign in with the store's admin account (email and password). Only accounts listed in the `admins`
   table get in; a normal customer account sees "this account is not a store admin".
3. In the admin you can see every order from every device, change an order's status, search and filter
   orders, open a sales view (units, revenue, best sellers, last 7 days), add products, and edit names,
   descriptions, prices, stock, discount and the product photo.

## Product photos

The admin uploads a photo per product; it is resized in the browser (longest side 1200 px, JPEG 0.82) and
stored in the project's public storage bucket `product-images`. The row keeps only the public URL in
`products.photo`. Anyone can read the bucket; only admins can upload, replace or delete. A product with no
photo keeps the drawn SVG bottle.

## Accounts

Customers sign up with name, phone, email and password. Passwords are checked by Supabase, never by this
page. A signed-in customer's name, phone and address fill the checkout, and "my orders" shows their orders
from any device.

## Sound

Site sound is off by default. The header button turns it on or off, and the choice is remembered in the
browser (key `mp_sound`).
