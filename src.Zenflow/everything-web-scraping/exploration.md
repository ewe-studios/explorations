---
location: /Volumes/MacSSD/GitSources/src.Zernio/everything-web-scraping
repository: git@github.com:davidteather/everything-web-scraping.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 6afdda03e1b84d64a8e460f6e7265a60a87bdbdc
language: Python and Markdown
---

# everything-web-scraping · Recognize a local teaching environment

This course organizes exercises into numbered folders. Its mock sites give the lessons their own local inputs. The examples do not implement the Zernio service.

```mermaid
flowchart TD
    N0_0["Lesson"] --> N0_1["Local site definition"] --> N0_2["Exercise"]
```

## Trace the boundary

The static page lesson pairs an activity with a site and a test module. Its dependency list identifies the Python tools. The compose file defines which local application provides the example input.

`everything-web-scraping/003-beautiful-soup-with-static-site-and-server-side-rendered-web-scraping/docker-compose.yml:1`

```yml
version: '3.9'

services:
  website:
    build:
      context: ./website
    ports:
      - 3000:3000
```


`everything-web-scraping/003-beautiful-soup-with-static-site-and-server-side-rendered-web-scraping/requirements.txt:1`

```txt
beautifulsoup4==4.12.2
requests==2.31.0
pytest==7.4.0
```


```mermaid
flowchart TD
    N0_0["Local fixture"] --> N0_1["Activity"] --> N0_2["Lesson test"]
```

## What to check

**Key insight** A passing exercise establishes behavior against the lesson fixture. It cannot verify Zernio authentication or delivery. Keep the mock site distinct from the simulated Zernio endpoints in Madison.

`everything-web-scraping/003-beautiful-soup-with-static-site-and-server-side-rendered-web-scraping/test.py:1`

```py
# Grades submission.py on the test cases
# Don't look inside this if you haven't passed the tests yet

from activities import WEBSITE_BASE_URL, title_and_prices, product_colors, product_materials, highest_reviewed, product_availability, product_reviews
import requests
from bs4 import BeautifulSoup
import pytest
```


## Reading order

- [Recognize a local teaching environment](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`6afdda03e1b84d64a8e460f6e7265a60a87bdbdc` · Python and Markdown · GNU GENERAL PUBLIC LICENSE

The source contains 147 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/everything-web-scraping`.
