---
location: /Volumes/MacSSD/GitSources/src.Zernio/zernio-blog
repository: git@github.com:zernio-dev/zernio-blog.git
explored_at: 2026-12-26T15:56:32+00:00
revision: ec4d22cb382ac5dadcb275b98a84ee7603bcab54
language: JavaScript and Markdown
---

# zernio-blog · Compare two WhatsApp delivery paths

The tutorial keeps direct Meta calls and Zernio calls in one script. The function you select determines the recipient format, credentials and endpoint.

```mermaid
flowchart TD
    N0_0["Template or text"] --> N0_1["Direct Graph request"]
    N1_0["Bulk example"] --> N1_1["Zernio WhatsApp client"]
```

## Trace the boundary

The template function uses the phone number identifier in the Graph address. The Zernio example constructs a client with ZERNIO_API_KEY. A broadcast example first creates a list. Separate calls send immediately or schedule a broadcast.

`zernio-blog/whatsapp-api-tutorial/index.js:6`

```js
const Zernio = require("@zernio/node").default;
const zernio = new Zernio({ apiKey: process.env.ZERNIO_API_KEY });

async function sendTemplateMessage() {
	const response = await axios({
		url: `https://graph.facebook.com/v22.0/${process.env.WHATSAPP_PHONE_NUMBER_ID}/messages`,
		method: "post",
		headers: {
			Authorization: `Bearer ${process.env.WHATSAPP_TOKEN}`,
			"Content-Type": "application/json",
		},
		data: JSON.stringify({
			messaging_product: "whatsapp",
			to: `${process.env.WHATSAPP_RECIPIENT_PHONE_NUMBER}`,
```


`zernio-blog/whatsapp-api-tutorial/index.js:97`

```js
async function sendWithZernio() {
	const { data } = await zernio.whatsapp.sendWhatsAppBulk({
		body: {
			accountId: process.env.ZERNIO_WHATSAPP_ACCOUNT_ID,
			recipients: [
				{
					phone: `${process.env.WHATSAPP_RECIPIENT_PHONE_NUMBER}`,
					variables: { 1: "David", 2: "Bread and Butter" },
				},
			],
			template: {
				name: "order_ready",
				language: "en",
			},
		},
	});
	console.log(`Sent: ${data.summary.sent}, Failed: ${data.summary.failed}`);
```


```mermaid
flowchart TD
    N0_0["Create broadcast"] --> N0_1["Choose send time"] --> N0_2["Send now or schedule"]
```

## What to check

**Key insight** The tutorial’s bulk operation differs from replying inside R8. ZernFlow also has a local broadcast queue. Identify the owner of the schedule before looking for a missing job. Loading the script alone does not select a tutorial function.

`zernio-blog/whatsapp-api-tutorial/index.js:116`

```js
async function createBroadcastList() {
	const { data } = await zernio.whatsapp.createWhatsAppBroadcast({
		body: {
			accountId: process.env.ZERNIO_WHATSAPP_ACCOUNT_ID,
			name: "Monthly Newsletter",
			template: {
				name: "order_ready",
				language: "en",
				components: [
					{
						type: "body",
						parameters: [
							{ type: "text", text: "{{1}}" },
```


`zernio-blog/whatsapp-api-tutorial/index.js:146`

```js
async function sendInstantMessage() {
	const { data } = await zernio.whatsapp.sendWhatsAppBroadcast({
		path: { broadcastId: "BROADCAST_ID_FROM_FUNCTION_ABOVE" },
	});
	console.log(`Sent: ${data.sent}, Failed: ${data.failed}`);
}

async function scheduleBroadcast() {
	await zernio.whatsapp.scheduleWhatsAppBroadcast({
		path: { broadcastId: "BROADCAST_ID_FROM_FUNCTION_ABOVE" },
		body: { scheduledAt: "2026-03-22T19:41:00.000Z" },
	});
	console.log("Broadcast scheduled for 2026-03-22T19:41:00.000Z");
}

console.log("---- Call any function within this file ----");
```


## Reading order

- [Compare two WhatsApp delivery paths](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`ec4d22cb382ac5dadcb275b98a84ee7603bcab54` · JavaScript and Markdown · No root license file located

The source contains 7 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-blog`.
