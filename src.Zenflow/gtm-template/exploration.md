---
location: /Volumes/MacSSD/GitSources/src.Zernio/gtm-template
repository: git@github.com:zernio-dev/gtm-template.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 1e29ec457467f6cd212a176e4cfff44acc563f89
language: Tag template
---

# gtm-template · Follow a browser tag from site key to callback

The Google Tag Manager template loads the Zernio tracking script with a site key. It selects the browser action from the configured tag type.

```mermaid
flowchart TD
    N0_0["Tag settings"] --> N0_1["Trim site key"] --> N0_2["Encode script address"] --> N0_3["Load tracking script"]
```

## Trace the boundary

An event tag selects a predefined name or trims the custom name. An identify tag follows a different branch. The helper copies present fields and drops empty values. Check the selected branch when the script loads but an event is missing.

`gtm-template/template.tpl:282`

```tpl
const injectScript = require('injectScript');
const callInWindow = require('callInWindow');
const encodeUriComponent = require('encodeUriComponent');
const makeString = require('makeString');
const queryPermission = require('queryPermission');

const siteKey = makeString(data.siteKey).trim();
const scriptUrl = 'https://edge.zernio-edge.com/z.js?s=' + encodeUriComponent(siteKey);

function present(value) {
  return value !== undefined && value !== null && makeString(value) !== '';
}

function only(fields, keys) {
  const kept = {};
  keys.forEach(function (key) {
    if (present(fields[key])) kept[key] = fields[key];
  });
  return kept;
```


`gtm-template/template.tpl:303`

```tpl
function send() {
  if (data.tagType === 'event') {
    const name = data.eventName === 'custom' ? makeString(data.customEventName).trim() : data.eventName;
    callInWindow('zernio', 'track', name, only(data, ['value', 'currency', 'orderId', 'eventId']));
  } else if (data.tagType === 'identify') {
    callInWindow('zernio', 'identify', only(data, ['email', 'phone', 'externalId']));
  }
  data.gtmOnSuccess();
}

if (queryPermission('inject_script', scriptUrl)) {
  injectScript(scriptUrl, send, data.gtmOnFailure, 'zernio');
} else {
  data.gtmOnFailure();
}
```


```mermaid
flowchart TD
    N0_0["Load succeeds"] --> N0_1["Dispatch configured action"] --> N0_2["Success callback"]
    N1_0["Load fails"] --> N1_1["Failure callback"]
```

## What to check

**Key insight** The callback reports the tag operation. A completed callback cannot establish attribution or confirm a purchase. The embedded tests replace the script loader and exercise both outcomes.

`gtm-template/template.tpl:422`

```tpl
    mock('injectScript', function (url, onSuccess, onFailure, cacheToken) { loaded = url + ' ' + cacheToken; onSuccess(); });
    runCode({ tagType: 'base', siteKey: ' zs_Abc123 ' });
    assertThat(loaded).isEqualTo('https://edge.zernio-edge.com/z.js?s=zs_Abc123 zernio');
    assertApi('callInWindow').wasNotCalled();
    assertApi('gtmOnSuccess').wasCalled();
- name: Tracks a purchase after the tag loads, leaving out empty fields
  code: |-
    runCode({ tagType: 'event', siteKey: 'zs_Abc123', eventName: 'Purchase', value: '49.90', currency: 'EUR', orderId: '', eventId: 'order_1' });
    assertApi('callInWindow').wasCalledWith('zernio', 'track', 'Purchase', { value: '49.90', currency: 'EUR', eventId: 'order_1' });
    assertApi('gtmOnSuccess').wasCalled();
```


`gtm-template/template.tpl:442`

```tpl
    mock('injectScript', function (url, onSuccess, onFailure) { onFailure(); });
    runCode({ tagType: 'event', siteKey: 'zs_Abc123', eventName: 'Lead' });
    assertApi('callInWindow').wasNotCalled();
    assertApi('gtmOnFailure').wasCalled();
setup: |-
```


## Reading order

- [Follow a browser tag from site key to callback](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`1e29ec457467f6cd212a176e4cfff44acc563f89` · Tag template · Apache License

The source contains 5 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/gtm-template`.
