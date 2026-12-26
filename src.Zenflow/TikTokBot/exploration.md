---
location: /Volumes/MacSSD/GitSources/src.Zernio/TikTokBot
repository: git@github.com:davidteather/TikTokBot.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 6c92eeaea57634bb8b226c2af5f8908f51445fac
language: Python
---

# TikTokBot · Locate the older media script boundary

TikTokBot is a standalone Python media script. It imports TikTokApi and works with local files. Its output directories are separate from ZernFlow message attachments.

```mermaid
flowchart TD
    N0_0["Script"] --> N0_1["Local folders"] --> N0_2["Video measurements"]
```

## Trace the boundary

The helper functions determine duration and size before scaling. The script also expects a particular version of the TikTok client. Compare the dependency file with the imported class before assuming that the adjacent client works.

`TikTokBot/tiktokbot.py:7`

```py
from TikTokApi import TikTokApi


# Creates new folders
if not os.path.isdir('output'):
    os.mkdir('output')

if not os.path.isdir('downloaded'):
    os.mkdir('downloaded')
```


`TikTokBot/tiktokbot.py:19`

```py
def getLength(pathtofile):
    secsval = os.popen('''ffprobe -i ''' + pathtofile +
                       ''' -show_entries format=duration -v quiet -of csv="p=0"''').read()
    secsval.replace("\n", "")
    secs = float(secsval)
    return secs

def getSize(pathtofile):
    size = os.popen(
        "ffprobe -v error -select_streams v:0 -show_entries stream=width,height -v quiet -of csv=s=x:p=0 " + pathtofile).read()
    return int(size.split("x")[0]), int(size.split("x")[1])
```


```mermaid
flowchart TD
    N0_0["Input file"] --> N0_1["Dimensions"] --> N0_2["Scale decision"]
```

## What to check

**Key insight** Top-level directory creation is a side effect of loading the script. Source inspection can establish that fact without executing the script. A local output file has no automatic route into a Zernio conversation.

`TikTokBot/tiktokbot.py:32`

```py
def calculateScale(pathtofile):
    width, height = getSize(pathtofile)

    ratio = width / height
    if height > 1080:
        # Too tall
        shorten = height - 1080
        delength = shorten * ratio

        return width - delength, height - shorten
```


`TikTokBot/requirements.txt:1`

```txt
TikTokApi
```


## Reading order

- [Locate the older media script boundary](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`6c92eeaea57634bb8b226c2af5f8908f51445fac` · Python · MIT License

The source contains 8 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/TikTokBot`.
