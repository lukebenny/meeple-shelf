<!--
As a Hokie, I will conduct myself with honor and integrity at all times. I will not lie,
cheat, or steal, nor will I accept the actions of those who do.

During the preparation of this assignment, Luke Benny used Claude in writing the
code,tests and documentation in this project. After using this tool, I reviewed and edited
the content as needed to ensure its accuracy and take full responsibility for the content
in relation to grading.
-->

# Manual verification checklist (Week 9)

Run the container (see README), then open the forwarded port in a browser.

- [ ] Shelf shows 10 seeded games as cards
- [ ] Clicking a game opens its detail page
- [ ] Add a game with valid data -> redirected to its page with a green message
- [ ] Submit the empty form -> error summary plus a message under each bad field
- [ ] Stop and restart the container -> the added game is still on the shelf (volume works)
- [ ] Keyboard only: Tab reaches the skip link, menu, cards, every form field and the button; the focus outline is always visible
- [ ] Browser zoom 200% -> no horizontal scrolling and nothing overlaps
- [ ] Unknown URL (for example /nope) -> friendly 404 page