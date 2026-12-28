# 2 · Make PRICE answer once

By the end, a visitor who types PRICE should get one reply. Someone writing “I have a price complaint” should get nothing from this rule. Keep the practice workspace free of other rules for now. A builder rule can match every channel in that workspace.

## Draw the entire flow

```mermaid
flowchart TD
    A["Keyword Trigger · price · Exact match"] --> B["Send Message · The pass costs $12"]
```

1. Open **Flows → New Flow**. Change **Untitled Flow** to **Workshop PRICE**. Start on an empty canvas. The supplied templates use an older message format.
2. Drag **Keyword Trigger** onto the canvas. Select the box. Choose **Keyword** and change **Contains** to **Exact match**. Type `price` and press Enter or click **+**. Confirm the keyword appears in the list with the intended match type. Text left in the input does nothing.
3. Drag **Send Message** below it. Select that box. Choose **Add Message**. Enter this message. “The pass costs $12. Reply HOURS for opening times or HELP for a person.”
4. Drag from the bottom connector of the trigger to the top connector of the message. The line is the instruction to continue. Merely placing the boxes next to each other leaves them disconnected.
5. Select **Save**. Return to Flows and reopen the draft. Look for the keyword, the connecting line and the sentence. A fresh view checks that the work survived saving.

## Prefer a ready-made draft?

[Open the PRICE example](../examples/price.json). Save the JSON file, then choose **Flows → Import**, select `price.json`, inspect the preview and confirm **Import**. The new name ends in `(imported)`. Use either the imported flow or your hand-built one. Keep just one published copy.

JSON is text with named fields. In the file, `nodes` contains two boxes and `edges` contains a line from `start` to `reply`. The reply stores an array because one box can send more than one message. The important part looks like this.

```json
{
  "messages": [
    {"text": "The pass costs $12. Reply HOURS for opening times or HELP for a person."}
  ]
}
```

Import checks the name and two arrays. It cannot tell whether every operation works. Inspect imported URLs, credentials, workspace identifiers and outbound text before publishing someone else's file.

## Test without sending

Open **Test**, enter `price` under **Simulated Message** and select **Run Test**. Read the steps from top to bottom. You want to see the expected sentence once. If you see an empty message, reopen the send box and inspect its list. If the trace stops immediately, check the connecting line.

Try `price today`. The preview can show a match because it checks whether the word occurs anywhere. The incoming message handler honors Exact match. This is why the next test matters.

## Publish and prove the rule

Publish only in the test workspace. **Publish** saves the graph, asks the server to take a version snapshot and rebuilds the searchable trigger records. Reload and check the published status. From the visitor's account send these separately. Wait for each result before continuing.

| Send exactly this | Expected from PRICE | What it tests |
|---|---|---|
| `PRICE` | One $12 reply | Uppercase input |
| `price` | One more reply | A new message can start another run |
| `price today` | Silence | Additional words |
| `price?` | Silence | Punctuation remains significant |
| `surprise` | Silence | Unrelated text |

On the visitor's device check the sender, thread, wording and number of replies. In Inbox verify that the negative messages arrived too. Otherwise silence proves nothing. HOURS and HELP are invitations for the next lesson.

## Fix the first failure

| You see | Try this |
|---|---|
| Nothing new in Inbox | Repeat the manual receipt test in [setup](19-setup.md). |
| Inbox receives PRICE but no run starts | Check publication, workspace, pause flag, Global Keywords and the exact spelling. Inspect the published trigger row if you have database access. |
| Run completes but the phone is silent | Reopen the draft's export. Confirm a trigger edge and a nonempty messages list. Compare [request and delivery](13-data-flow.md). |
| An older answer arrives | Compare the reopened graph with the exported file. Check for another matching flow and for a session waiting for input. |

**Stop point** · You can now answer a single predictable question without a language model. A second team member should be able to repeat both the positive and negative test.

## Offline check for developers

In `src.Zenflow` run `node check-flows.mjs` with Node 26 and a trusted checkout. The script loads all three lesson files, derives trigger records, calls the matcher, runs the simulator and executes each flow against a fake client. It checks one send per graph. It does not click through the browser, persist records or contact Zernio.

**Source trail** · [Publishing](03-publishing.md) · [Preview differences](10-editor.md) · `components/flow-actions.tsx` · `components/flow-builder/panels/SendMessagePanel.tsx`.

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [1 · Open a practice shop](19-setup.md)

Next · [3 · Turn a single reply into a useful menu](21-menu.md)
