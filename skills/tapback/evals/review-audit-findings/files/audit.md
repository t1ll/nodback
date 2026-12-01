# Accessibility audit, shop.example.com (8 findings)
1. Checkout "Pay" button has contrast 2.8:1 (needs 4.5:1). Fix: darken to #1d4ed8.
2. Product images on /shoes/ have empty alt text. Fix: generate alt from product name + colour.
3. Cookie banner traps keyboard focus; Esc does nothing. Fix: add Esc handler and focus return.
4. Search field has no label, only a placeholder. Fix: add visually hidden <label>.
5. Carousel on home auto-advances every 3 s with no pause. Fix: add pause button, stop on hover/focus.
6. Error messages on signup form are red text only. Fix: add icon + aria-live region.
7. Headings skip from h1 to h4 on /about/. Fix: renumber to h2/h3.
8. PDF size guide is a scanned image. Fix: replace with an HTML table.
