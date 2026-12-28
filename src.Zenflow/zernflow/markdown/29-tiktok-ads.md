# 11 · Turn a product into a TikTok video and an ad draft

You sell a pocket watercolor kit. You want to show how the brush works, let the shop owner review the video on their phone and prepare a paid campaign without starting it. After someone clicks, your team should be able to answer questions about the kit.

[Open the product video worksheet](../examples/creative-worksheet.html). Replace the sample details, compare two opening shots, download a brief and prepare a ZernFlow reply. The worksheet runs locally. It makes no API calls and has no Publish button. Use a browser to open the HTML file if your Markdown viewer shows its source.

**Finish line for this exercise** · One reviewed video, one saved ad draft, zero public posts and zero new paid campaigns in delivery. Only send a video to a creator's TikTok inbox if they ask for that handoff. You can prepare the entire ad draft without that step.

## First choose what “draft” means

A **creative** is the video, words and sound a person sees. An **organic post** is content a creator shares on TikTok. A **paid ad** adds an advertiser, audience, budget and delivery settings. The same video file can be used for both.

| Where should the work wait? | Use | What the reviewer gets |
|---|---|---|
| On this computer | Worksheet and exported MP4 | A local brief and file. Nothing leaves the device. |
| In Zernio | Post-level `isDraft: true` | A saved post in Zernio. No TikTok notification. |
| On the creator's phone | TikTok Content Posting API inbox upload, or Zernio's TikTok platform draft option | A notification to open the editor. The creator decides whether to post. |
| In the advertiser's account | TikTok Ads Manager Draft Mode | An editable campaign, ad group and ad. Nothing submitted for delivery. |

**If your only goal is a paid ad draft, go from the finished MP4 straight to step 5.** Posting the video on a public profile first is unnecessary for that exercise. A paused ad is already a created advertising object. It is a different state from an unfinished draft.

```mermaid
flowchart TD
    A[Product facts and owned footage] --> B[Make two opening shots]
    B --> C[Owner previews one final MP4]
    C --> D{Who needs to review it?}
    D -->|Internal team| E[Save in Zernio]
    D -->|Creator| F[TikTok inbox upload]
    D -->|Advertiser| G[Attach file in Ads Manager]
    E --> H[Stop for approval]
    F --> H
    G --> I[Verify Draft saved]
    I --> H
```

These are independent choices. An inbox upload does not create an ad, and saving an ad draft does not require sending another copy to the creator. See [TikTok's upload guide](https://developers.tiktok.com/docs/en/content-posting-api-get-started-upload-content), [Zernio's draft destinations](https://docs.zernio.com/platforms/tiktok/posts) and [TikTok Ads Manager Draft Mode](https://ads.tiktok.com/resources/help/article/about-draft-mode).

## 1 · Give the creative a job

Open the worksheet. Use these fictional details for the first pass. On your second pass use a real product you can photograph. Change every field, including the price and destination.

| Question | Example | What to verify |
|---|---|---|
| Who is this for? | Someone sketching on a train | Choose one situation the viewer recognizes. |
| What is awkward today? | Balancing a separate cup of water | Show the problem without exaggerating it. |
| What changes? | The brush holds water | Confirm that the product actually works this way. |
| What can the camera prove? | Fill the brush, pick up paint, draw a blue stripe | Film the real action in one take. |
| What's included? | Six colors and one refillable brush for $18 | Match the actual product page and current offer. |
| What should a viewer do? | See the contents on the product page | Confirm the mobile page opens to this kit. |
| What might they ask next? | Can I refill it? | Give the page an optional Instagram chat link and the keyword KIT. |

Avoid combining a purchase, a follow and a comment request in one short ad. Give viewers one next step. In this example the ad takes them to the product page. The chat option lives there.

## 2 · Make two versions a beginner can film

A **hook** is the opening moment that earns the next few seconds. Change just that moment between A and B. Keep the rest of the clip, offer and destination identical.

| Time | Camera | Spoken line or caption |
|---|---|---|
| 0–2 seconds, A | Put a water cup beside a small sketchbook on a narrow table | “Where would you put the water?” |
| 0–2 seconds, B | Open on a fresh blue stripe with the brush in frame | “The water is in the brush.” |
| 2–8 seconds, both | Show the real reservoir and the brush picking up blue paint | “Fill the handle, pick a color and paint.” |
| 8–12 seconds | Lay out the actual six pans and brush | “Six colors and one refillable brush. $18.” |
| 12–15 seconds | Hold the kit still beside the finished sketch | “See what’s in the kit.” |

**Film it yourself.** Use a vertical phone, soft window light and a steady support. Wipe the lens, lock focus on the brush and record the full demonstration before cutting it. Keep labels away from the lower edge and right-side controls. Watch once muted. If you cannot tell where the water came from, fix that shot first.

**Generate an opening with TikTok Symphony.** Start with an image you own. In [Symphony Creative Studio](https://ads.tiktok.com/resources/help/article/how-to-generate-videos-with-symphony-creative-studio), choose **Create → Image to video**, upload the photo, select an available model and duration, then generate a short shot. Paste the worksheet's prompt or try this one.

```text
Use my reference photo of the six-pan paint kit.
Vertical close-up on a small wooden table in daylight.
Begin on the finished blue stripe. Slowly reveal the kit beside it.
Keep the pan count, brush shape, colors and packaging exactly as photographed.
Leave space above the kit for a caption. No added words or accessories.
```

Compare the result frame by frame with the original. Reject invented components, altered packaging or impossible demonstrations. Use real footage for product performance. Download the chosen clip, edit it together with the demonstration, then add captions in the editor. **The worksheet generates copy and prompts. A camera or video tool produces the MP4.**

For this lesson export a vertical 1080 × 1920 MP4 with H.264 video and fast-start metadata. Keep a clean master, then name the cuts `kit-A-v1.mp4` and `kit-B-v1.mp4`. Save the caption separately. TikTok video inbox drafts leave the caption and cover to the creator. [Zernio explains the mobile playback constraints](https://docs.zernio.com/platforms/tiktok/posts).

Before review, check permission for every asset, including audio, and retain applicable AI labels. When the creator eventually posts a product promotion, review the commercial disclosure choices with them. See [TikTok's creator guidance](https://developers.tiktok.com/docs/en/content-sharing-guidelines) and [Symphony's export guidance](https://ads.tiktok.com/resources/help/article/how-to-generate-videos-with-symphony-creative-studio).

## 3 · Save for review in Zernio

**Optional developer path.** Choose this when an editor should see the work before TikTok receives anything. The following is a request illustration. Use a server-side Zernio API key, an actual profile ID and an approved hosted file. The example address cannot deliver media.

```http
POST https://api.zernio.com/v2/posts
Authorization: Bearer YOUR_ZERNIO_API_KEY
Content-Type: application/json
Idempotency-Key: ONE_UNIQUE_KEY_FOR_THIS_SAVE

{
  "profileId": "YOUR_ZERNIO_PROFILE_ID",
  "isDraft": true,
  "content": "Six colors and one refillable brush for $18. See what’s in the kit.",
  "mediaItems": [
    {"type":"video","url":"https://media.example/kit-A-v1.mp4"}
  ]
}
```

This example deliberately files the draft under a profile with no posting destinations. Omit scheduling, queue and immediate publishing fields. Keep the returned post ID and read the saved draft back. Expect a saved post, no public URL and no creator notification. Reuse the same idempotency key only for a retry of the same request. A changed cut is a new revision.

A private draft can still reference a publicly readable media URL. If the product is confidential, keep it local until the owner authorizes sharing. For the hosted-file workflow, the [local media reference](../../zernio-api/markdown/58-media.md) distinguishes the temporary upload URL from the media URL used in the post.

**When the owner wants TikTok delivery through Zernio**, keep the API versions straight.

| Contract | Location of the TikTok inbox flag |
|---|---|
| Bundled v1 createPost example | Top-level `tiktokSettings.draft` set to true for the TikTok destination |
| Current v2 create post | `platforms[0].platformOptions.draft` set to true on the TikTok entry with its connected posting account ID |
| Both | Top-level `isDraft` holds the post inside Zernio. This differs from the platform option. |

For an immediate v2 handoff, Zernio also requires dispatch timing. **Without timing, a request can remain a Zernio draft. An immediate request missing the platform draft flag can publish publicly.** For a draft-only product, prefer the dedicated native inbox route below or validate a single TikTok destination and a literal boolean draft flag on your server before any dispatch. Block scheduling overrides, other destinations and requests missing recorded review and consent. Never substitute direct posting after an upload error.

For a Zernio handoff, inspect `GET /v2/posts/{postId}?include=platformOptions`. A TikTok entry marked `published` can mean the draft was handed over. Verify `platformOptions.draft` and ask the creator to open the notification. The Business app connection delivers under **Inbox → System notifications** on mobile. A developer app connection uses the Creator Inbox. Check there before sending again.

**References** · [Zernio v2 create post](https://docs.zernio.com/v2/posts/create-post) · [TikTok-specific settings](https://docs.zernio.com/platforms/tiktok/posts) · [Bundled v1 posts](../../zernio-api/markdown/64-posts.md). In the source checkout, see `zernio-python/openapi.yaml` at `tiktokVideoDraft`. Its example shows the media shape. Check dispatch timing separately.

## 4 · Upload through TikTok's API and stop at the creator's inbox

**Alternative to handing off through Zernio.** Choose one uploader per revision. This path uses TikTok's Content Posting API. It requires a registered app approved for `video.upload` and authorization from the intended TikTok user. It does not require a TikTok Ads API token. Never put access tokens into the worksheet or a flow export.

### Let the user decide first

Show the exact clip, filename, destination account and a button labeled **Send to my TikTok inbox for editing**. Explain that the user will finish inside TikTok. Provide Cancel. Record the person's choice against the specific file version and account. Changing either invalidates that choice. These are recommended controls for an application you build around the API.

### Initialize one small file

Choose a real MP4 in the worksheet to preview it locally and expand **Inspect native inbox request preview**. The worksheet calculates the byte counts for this small-file exercise. The worked example uses 4,194,304 bytes, or 4 MiB. Do not reuse that count for a different file.

```http
POST https://open.tiktokapis.com/v2/post/publish/inbox/video/init/
Authorization: Bearer TIKTOK_USER_ACCESS_TOKEN
Content-Type: application/json; charset=UTF-8

{
  "source_info": {
    "source": "FILE_UPLOAD",
    "video_size": 4194304,
    "chunk_size": 4194304,
    "total_chunk_count": 1
  }
}
```

The word **inbox** in the route matters. Do not call the direct video initialization endpoint. Send only the transfer details here. Check that `error.code` is `ok`. Save `data.publish_id` with this creative revision. Treat `data.upload_url` as a temporary secret. It includes the authorization for the file transfer.

### Transfer the bytes

Send a PUT to the exact returned URL, keeping the query string. Use the raw MP4 bytes as the body. Do not wrap the bytes in JSON or multipart form data. The last byte is the file size minus one because the first byte is zero.

```http
PUT RETURNED_UPLOAD_URL
Content-Type: video/mp4
Content-Length: 4194304
Content-Range: bytes 0-4194303/4194304

[raw bytes of kit-A-v1.mp4]
```

The final transfer returns 201. Finish within the upload URL's one-hour lifetime. For larger files follow the [transfer rules](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide) for chunk size, final remainder and ordered PUTs. The worksheet's 4 MiB cutoff keeps this exercise small. It is not TikTok's maximum video size.

### Verify the handoff

```http
POST https://open.tiktokapis.com/v2/post/publish/status/fetch/
Authorization: Bearer TIKTOK_USER_ACCESS_TOKEN
Content-Type: application/json; charset=UTF-8

{"publish_id":"VALUE_RETURNED_BY_INIT"}
```

| TikTok result | Your application's next action |
|---|---|
| `PROCESSING_UPLOAD` or `PROCESSING_DOWNLOAD` | Keep the same publish ID. Wait and check status again with backoff. |
| `SEND_TO_USER_INBOX` | Mark the handoff complete. Stop uploading. Ask the creator to open TikTok and inspect the clip. |
| `FAILED` | Read `fail_reason`. Resolve it before asking for a new attempt. |
| `PUBLISH_COMPLETE` | For an inbox upload, the creator has since posted it. Investigate if this was unexpected. |

The creator can open the inbox notification, inspect the clip and leave without tapping **Post**. The draft handoff ends here. A `publish_id` identifies the upload. It is not a public video ID, Spark authorization code or ad ID. TikTok limits pending uploads. Check existing handoffs before retrying.

**References** · [Initialize an inbox upload](https://developers.tiktok.com/docs/en/content-posting-api-reference-upload-video) · [Check status](https://developers.tiktok.com/docs/en/content-posting-api-reference-get-video-status) · [Approval and upload limits](https://developers.tiktok.com/docs/en/content-posting-api-get-started-upload-content).

## 5 · Prepare a paid TikTok ad and leave it in Draft Mode

Open the practice advertiser's **TikTok Ads Manager**. Keep the MP4 on hand. The account that can post a video and the advertiser that can spend money are distinct. Check the advertiser name, currency and selected TikTok identity before editing.

Think of the campaign as three nested decisions.

| Level | Question | Practice entry |
|---|---|---|
| Campaign | What outcome matters? | `Pocket kit / Product visits / Test`. Choose a traffic objective for product-page visits. |
| Ad group | Who should see it, when and under what limits? | `Delivery area / Mobile site`. Use only locations the shop serves. Record the proposed dates, audience, placement and owner-approved spending limit. |
| Ad | What will people see and where will they land? | `Kit A / Water cup`. Single video, approved identity, variant A, product page and a matching call to action. |

1. Open **Campaigns → Create**. Pick the objective and a campaign type available to your account. Look for **Draft saved**. If that acknowledgment never appears, check the account and draft limits before continuing.
2. Name the campaign. Review the budget controls at the campaign and ad group levels. Use only the owner's proposed limits. Check the currency, time zone and end date. A future start time still permits delivery later if submitted.
3. Configure the ad group for the website and intended audience. Select the optimization event you can actually verify. If the goal changes from visits to purchases, verify the purchase event with a test checkout before judging sales.
4. At the ad level, choose the identity and **Single video**. Use **Library → Upload** or select an existing approved asset. Choose the final MP4, add the ad text and a suitable call to action. Enter the product page as the destination. Preview the clip with the TikTok controls visible.
5. If you need a second draft, repeat at the ad level with variant B. Name it `Kit B / Blue stripe`. Keep everything else consistent except the tracking label. Creating two drafts alone does not run a randomized test.
6. **Stop before Submit or Publish.** Wait for the saved confirmation. Leave the editor, return to the campaign list and reopen the draft. Verify the identity, video, destination, ad group, budget and draft state. Ask the reviewer to reopen it too. If anything is missing, leave it unsubmitted.

Example destination for a rehearsal, using a reserved domain. Replace it with the shop's actual address before real use.

```text
https://shop.example/kit?utm_source=tiktok&utm_medium=paid_social&utm_campaign=pocket_kit&utm_content=water_cup
```

Use `blue_stripe` as the second ad's `utm_content`. Those labels tell the website which link was clicked. They do not automatically follow someone into a separate social conversation.

For the current interface, use [TikTok's campaign instructions](https://ads.tiktok.com/resources/help/article/campaign-set-up), [ad configuration](https://ads.tiktok.com/resources/help/article/ad-set-up) and [Draft Mode reference](https://ads.tiktok.com/resources/help/article/about-draft-mode).

### What if the creator already posted the clip?

A **Spark Ad** can use an existing authorized TikTok post. For that route choose the linked account's eligible post or obtain authorization from its creator. Confirm the authorization period and identity. The notification from step 4 is not an eligible existing post. TikTok also offers a push workflow for new creatives. Keep this exercise at draft review. [TikTok explains the two Spark workflows](https://ads.tiktok.com/resources/help/article/spark-ads-creation-guide/).

### Where does the advertising API fit?

Use a separate ads connection for advertising. In [Zernio's TikTok Ads API](https://docs.zernio.com/platforms/tiktok-ads), `GET /v2/ad-accounts?platform=tiktok` lets an authorized operator identify the advertiser. Record the returned Zernio `id` separately from `platformAdAccountId`. Neither is the posting account ID from step 3.

The connected ads API also offers creation and boost operations. Keep these writes out of a draft-only integration. The [bundled v1 changes contract](../../zernio-api/markdown/13-ad-changes.md) describes staging TikTok edits. Its source at `zernio-python/openapi.yaml:710` limits staged creates to Meta and Google. I could not verify a Zernio endpoint that creates a new TikTok Ads Manager Draft Mode object. Use the Ads Manager steps above for that result. A project that needs a programmable approval queue can store the creative, targeting proposal and budget in its own database until review.

**Later, only after separate launch approval**, the advertiser reopens the draft, checks the exact cut and spending limits again, then uses Ads Manager's submission control. TikTok reviews submitted ads. Check the review result and actual delivery separately. Approval to send a clip to someone's inbox never grants permission to buy advertising.

## 6 · Give ZernFlow a useful job after the click

This checkout's `zernflow/lib/platforms.ts` lists Instagram, Facebook, WhatsApp, Twitter, Telegram, Bluesky and Reddit. Sync skips TikTok. The local receiver handles `message.received` and `comment.received`. A TikTok impression, click or `lead.received` event cannot directly start a ZernFlow conversation here. The nearby TikTok repositories are separate projects.

Use a product page as the bridge. Visitors can buy immediately or choose to ask a question on a supported channel.

```mermaid
sequenceDiagram
    participant V as Visitor
    participant P as Product page
    participant I as Shop Instagram
    participant Z as Zernio
    participant F as ZernFlow
    V->>P: Open product link
    P-->>V: Show price, checkout and optional chat
    V->>I: Send KIT
    I->>Z: Incoming message
    Z->>F: message.received
    F->>Z: Reply on the Instagram thread
    Z->>I: Deliver kit information
    I-->>V: Read the answer
```

1. On the page add “Questions? Message our shop on Instagram and send KIT.” Use the connected shop's messaging link. The visitor must send the word. A page view alone gives you no conversation.
2. In the [worksheet](../examples/creative-worksheet.html) enter the verified offer, benefit and keyword. Download **flow JSON**. The generated flow contains just an exact keyword and a message. It cannot upload videos, create ads or change budgets.
3. In the test workspace use **Flows → Import**. Open the new draft. Inspect the trigger, sentence and connecting line. Keep the shop staffed if your reply invites questions. Follow [the first-reply rehearsal](20-first-reply.md) before publishing even this practice flow.
4. From another account send KIT once. Expect a single reply on that Instagram thread. Send `kit please` and expect no response from this exact rule. Check other channels too because a builder keyword is workspace-wide. Rehearse without running an ad by opening the test page yourself.
5. If the visitor asks “Can I buy replacement brushes?”, a person can answer in [Inbox](23-people.md). Add a second exact answer only when staff agree on the facts.

For native TikTok lead forms, route leads to a separate approved receiver or CRM. The [Zernio event catalog](../../zernio-api/markdown/126-events.md) includes lead events. Mapping them to an opted-in contact and an eligible messaging channel requires additional integration work. A captured lead alone provides no existing Instagram conversation.

## 7 · Measure the result without confusing clicks and customers

Use the same time window for each comparison. Record creative version, advertiser, destination and measurement source. These are fictional results from a later, approved campaign.

| Metric | A · Water cup | B · Blue stripe |
|---|---|---|
| Ad impressions | 10,000 | 10,000 |
| Destination clicks | 200 | 150 |
| Click rate | 2% | 1.5% |
| Verified orders | 4 | 6 |
| Spend | $40 | $42 |
| Spend per order | $10 | $7 |

A brought more clicks. B had lower spend per recorded order. To compute that last row divide spend by verified orders. If there are no orders, report the spend and zero orders instead of a zero acquisition cost. These small totals are a reason to investigate, not proof of a durable winner.

Use Ads Manager or [advertising reads](../../ads-dashboard/markdown/00-overview.md) for spend and clicks, checkout for orders and [ZernFlow Analytics](27-operations.md) for flow runs. See [conversion tracking](../../ad-conversion-tracking/markdown/00-overview.md) for avoiding duplicate reporting. A shared KIT keyword cannot identify which ad a person saw. For a rough referral count, use KITA and KITB on different landing pages and import two corresponding flows. Count them as keyword responses. Do not infer customer identity from those words.

## 8 · Test the handoff before trusting it

| Rehearsal | Passing result |
|---|---|
| Owner cancels after preview | No upload request, campaign submission or destination change |
| Someone replaces the reviewed MP4 | Review starts again for the new revision |
| Wrong TikTok account selected | Handoff stops before initialization |
| Transfer result is uncertain | Look up the saved publish ID before starting another upload |
| Creator sees a notification | Owner can view the draft without posting. No ad was created by the upload. |
| Reviewer reopens Ads Manager | Correct advertiser and creative, still in Draft Mode |
| Visitor opens the test page and leaves | No automatic outreach |
| Visitor voluntarily sends KIT | One supported-channel reply. No change to ad settings. |

**Keep three decisions separate** · The product owner approves the creative. The creator decides whether to post. The advertiser approves spending. One person can hold all three roles, but each decision needs its own explicit action.

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md) · [Creative worksheet](../examples/creative-worksheet.html)

Previous · [10 · Design your own service](28-playbook.md)

Next · [Follow one reply through ZernFlow](00-overview.md)
