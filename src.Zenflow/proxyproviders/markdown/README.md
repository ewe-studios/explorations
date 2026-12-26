# proxyproviders · Locate the provider abstraction

This Python library separates the source of proxy records from the algorithm that selects one. TikTokApi imports these abstractions. The ZernFlow Node client has a different transport.

[All repositories](../../README.md) · [TikTok-Api](../../TikTok-Api/markdown/README.md) · [everything-web-scraping](../../everything-web-scraping/markdown/README.md)

## Reading order

- [Locate the provider abstraction](00-overview.md)

## Source snapshot

`4d4eed37be5734637a5f08647a426941fbfc9d88` · Python · MIT License

The source contains 67 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/proxyproviders`.


```text
tests                              20
.sphinx                            14
proxyproviders                     14
Root files                          9
.github                             6
examples                            3
.claude                             1
```

## Test entry points

Examples of tracked test files and fixtures follow. These paths describe the source snapshot. No application tests were run for this documentation.


```text
tests/__init__.py
tests/conftest.py
tests/integration/test_algorithms_integration.py
tests/integration/test_brightdata_algorithms_integration.py
tests/integration/test_brightdata_integration.py
tests/integration/test_webshare_integration.py
tests/local_servers.py
tests/providers/test_brightdata.py
tests/providers/test_proxy_list.py
tests/providers/test_webshare.py
tests/test_algorithms.py
tests/test_client_compat.py
tests/test_exceptions.py
tests/test_formats.py
```
