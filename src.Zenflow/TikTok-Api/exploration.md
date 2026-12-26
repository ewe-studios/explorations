---
location: /Volumes/MacSSD/GitSources/src.Zernio/TikTok-Api
repository: git@github.com:davidteather/TikTok-Api.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 3df209ca519c99146acffb8a77d0d9fddd907132
language: Python
---

# TikTok-Api · Identify the independent TikTok client

TikTokApi is a Python client with browser session state and separate objects for users, videos and sounds. ZernFlow has no TikTok branch in its message adapter.

```mermaid
flowchart TD
    N0_0["Python caller"] --> N0_1["TikTokApi"] --> N0_2["Domain objects"]
```

## Trace the boundary

The module imports the proxy provider interface and defines a session type. Its constructor and session methods belong to this client. They do not accept the local ZernFlow channel record as their unit of execution.

`TikTok-Api/TikTokApi/tiktok.py:22`

```py
from proxyproviders import ProxyProvider
from proxyproviders.algorithms import Algorithm
from proxyproviders.models.proxy import ProxyFormat
```


`TikTok-Api/TikTokApi/tiktok.py:29`

```py
from .api.user import User
from .api.video import Video
from .api.sound import Sound
from .api.hashtag import Hashtag
from .api.comment import Comment
from .api.trending import Trending
from .api.search import Search
```


```mermaid
flowchart TD
    N0_0["Client instance"] --> N0_1["Session state"]
    N1_0["Video object"] --> N1_1["Video operations"]
```

## What to check

**Key insight** TikTokBot expects an older get_instance entry point. That name is absent from this checkout’s main class. A matching import name alone cannot prove compatibility.

`TikTok-Api/TikTokApi/tiktok.py:45`

```py
class TikTokPlaywrightSession:
    """A TikTok session using Playwright"""

    context: Any
    page: Any
    proxy: str = None
    params: dict = None
    headers: dict = None
    ms_token: str = None
    base_url: str = "https://www.tiktok.com"
```


`TikTok-Api/TikTokApi/tiktok.py:77`

```py
    def __init__(self, logging_level: int = logging.WARN, logger_name: str = None):
        """
        Create a TikTokApi object.

        Args:
            logging_level (int): The logging level you want to use.
            logger_name (str): The name of the logger you want to use.
        """
        self.sessions = []
        self._session_recovery_enabled = True
```


## Reading order

- [Identify the independent TikTok client](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`3df209ca519c99146acffb8a77d0d9fddd907132` · Python · MIT License

The source contains 109 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/TikTok-Api`.
