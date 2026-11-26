<!--
As a Hokie, I will conduct myself with honor and integrity at all times. I will not lie,
cheat, or steal, nor will I accept the actions of those who do.

During the preparation of this assignment, Luke Benny used Claude in writing the
code,tests and documentation in this project. After using this tool, I reviewed and edited
the content as needed to ensure its accuracy and take full responsibility for the content
in relation to grading.
-->

# Meeple Shelf

A playful, accessible board game collection tracker built for the Software Engineering unit project.

## Overview and purpose
Meeple Shelf keeps a shelf of the board games you own: how many people can play, how long a game takes, how hard it is, and notes. Visitors can browse the shelf, open a game's page, and add a new game.

Pages: **Shelf** (`/`), **Game detail** (`/games/<id>`), **Add a game** (`/add`), **Game Night Picker** (`/picker`) and **About** (`/about`).

Data stored in SQLite (`games` table): title, minimum and maximum players, play minutes, difficulty, notes and the date added.

Flagship feature (added in Week 10): the **Game Night Picker**. Enter how many people are playing, how many minutes you have, and what kind of night you want (any difficulty, Easy, Medium or Hard), and the site suggests up to three matching games from your shelf. Press the button again for a new set. The planned "mood" option became a difficulty choice, because difficulty is already stored for every game.

## Technologies
Python 3.12, Flask, Jinja2 templates, SQLite (the built-in `sqlite3` module), HTML, CSS, pytest, and Docker (Podman on rlogin).

## Folder structure
| Folder | Contents |
|---|---|
| `code/` | Flask app (`app.py`), database helpers (`db.py`), form validation (`validation.py`), templates and CSS |
| `data/` | `seed_games.json`, the starter games loaded on first run |
| `tests/` | pytest suite, saved results (`test_results.txt`) and a manual checklist |
| `docs/` | Supporting screenshots and documentation |
| `report/` | Home of the final report (Week 10) |

## Setup and run (container)
Requires Docker or Podman. On rlogin, the `docker` command runs Podman.

    git clone <repo URL>
    cd meeple-shelf
    docker build -t meeple-shelf .
    docker run --rm -d -p <PORT>:5000 -v meeple-data:/app/instance --name web meeple-shelf

Choose any free `<PORT>`. Then open `http://localhost:<PORT>` (use `127.0.0.1` if `localhost` does not work). On rlogin, forward the port in VS Code's Ports tab first.

The `meeple-data` volume keeps added games after the container restarts. Stop the container with:

    docker stop web

The app listens on both IPv4 and IPv6 inside the container, which port forwarding on rlogin needs.

## Reproduce the test results
With the image built, run the test suite inside the container:

    docker run --rm -v "$PWD/tests:/app/tests:Z" meeple-shelf python -m pytest tests -v

The saved output from the last run is in `tests/test_results.txt` (16 tests passing). Manual checks are listed in `tests/MANUAL_CHECKLIST.md`.

## Accessibility
Skip-to-content link, semantic landmarks, labeled form fields, an error summary that links to each field, visible keyboard focus, difficulty shown as text as well as color, a high-contrast palette, a responsive layout and reduced-motion-safe animation.

## Authors and contributions
Luke Benny: sole author. Planned the project, wrote the Flask, SQLite, HTML and CSS code, wrote the tests, and set up the container and repository.

An LLM (Claude) was used as an assistant for code suggestions and documentation drafts. All code was reviewed, tested and committed by the author.

## Live deployment (Discovery)
The final site runs in a container on the Discovery cluster (CS Launch):

http://lukebenny-meeple.discovery.cs.vt.edu/

Use eduroam or the VT VPN to reach it. To deploy a new version:

    docker build -t meeple-shelf .
    docker tag meeple-shelf container.cs.vt.edu/lukebenny/meeple-shelf/meeple-web:latest
    docker push container.cs.vt.edu/lukebenny/meeple-shelf/meeple-web:latest

Then redeploy the `meeple` deployment in the `lukebenny-week8` namespace on launch.cs.vt.edu (Workloads, Deployments, Redeploy). The deployment uses the `vt-registry` pull secret, container port 5000, and a `SECRET_KEY` environment variable.

Note: the database lives inside the container, so games added on the live site may reset when the pod restarts.
