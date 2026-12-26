---
location: /Volumes/MacSSD/GitSources/src.Zernio/proxyproviders
repository: git@github.com:davidteather/proxyproviders.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 4d4eed37be5734637a5f08647a426941fbfc9d88
language: Python
---

# proxyproviders · Locate the provider abstraction

This Python library separates the source of proxy records from the algorithm that selects one. TikTokApi imports these abstractions. The ZernFlow Node client has a different transport.

```mermaid
flowchart TD
    N0_0["Provider configuration"] --> N0_1["Provider instance"] --> N0_2["List of records"]
```

## Trace the boundary

ProxyConfig describes provider settings. ProxyProvider supplies a shared interface for concrete implementations. The listing operation has a refresh argument. Selection belongs to the algorithm interface.

`proxyproviders/proxyproviders/proxy_provider.py:17`

```py
class ProxyConfig:
    """Provides standard shared configuration options for all proxy providers.

    Example:

    .. code-block:: python

        from proxyproviders import Webshare, ProxyConfig
```


`proxyproviders/proxyproviders/proxy_provider.py:47`

```py
class ProxyProvider(ABC):
    """
    Base class for all proxy providers that provides shared functionality across all providers.

    You'll need to use a specific provider to fetch proxies and this shouldn't directly be initialized. However, this class is useful for
    type hinting and for creating custom providers that are not included in the library, although consider contributing them to the library if you are making them.

    :param config: Configuration for the proxy provider. View the ProxyConfig class docs for more information.
    """

    def __init__(self, config: Optional[ProxyConfig] = None):
        if config is None:
            config = ProxyConfig()
```


```mermaid
flowchart TD
    N0_0["Provider returns records"] --> N0_1["Selection policy"] --> N0_2["Selected record"]
```

## What to check

**Key insight** A provider change and a selection policy change affect different responsibilities. The import in TikTokApi establishes a code relationship. Co-location with ZernFlow establishes no such link.

`proxyproviders/proxyproviders/proxy_provider.py:77`

```py
    def list_proxies(self, force_refresh: bool = False) -> List[Proxy]:
        """
        Returns the stored proxies, fetching them from the provider first when they are
        missing or older than ``refresh_interval``.

        Safe to call from several threads: when the list is stale only one thread fetches
```


`proxyproviders/proxyproviders/algorithms.py:11`

```py
class Algorithm(ABC):
    """Base class for proxy selection algorithms.

    Users can extend this class to create custom proxy selection logic.

    Example:
        >>> class MyAlgorithm(Algorithm):
        ...     def select(self, proxies):
        ...         return proxies[0]  # Always return first proxy
```


## Reading order

- [Locate the provider abstraction](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`4d4eed37be5734637a5f08647a426941fbfc9d88` · Python · MIT License

The source contains 67 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/proxyproviders`.
