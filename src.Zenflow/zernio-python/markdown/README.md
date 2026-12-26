# zernio-python · Find the implementation behind both Python imports

The public zernio package re-exports the late package. Zernio constructs resource objects for groups of operations. This checkout also contains the version 1 OpenAPI contract used in this guide.

[All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

## Reading order

- [Find the implementation behind both Python imports](00-overview.md)
- [Trace a tool call into the Python client](01-tools.md)

## Source snapshot

`fee01ac3947c3e72e999693df7fa820b488e607d` · Python · Apache License

The source contains 376 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-python`.


```text
src                               224
tests                              88
apps-src                           23
Root files                         16
scripts                             9
examples                            7
.github                             5
docs                                3
.railway                            1
```

## Declared scripts and runtime dependencies


```text
railway:plan    railway config plan
railway:apply    railway config apply
```

## Test entry points

Examples of tracked test files and fixtures follow. These paths describe the source snapshot. No application tests were run for this documentation.


```text
tests/__init__.py
tests/conftest.py
tests/fixtures/chatgpt_live_instructions.txt
tests/fixtures/chatgpt_live_tools.json
tests/fixtures/v2_any_of_group_operations.json
tests/test_accounts_phone_platform.py
tests/test_accounts_unknown_platform.py
tests/test_ad_update_timeouts.py
tests/test_chatgpt_generated_tools.py
tests/test_chatgpt_server.py
tests/test_client.py
tests/test_dockerfile_signals.py
tests/test_exhaustive.py
tests/test_generated_mcp_annotations.py
```
