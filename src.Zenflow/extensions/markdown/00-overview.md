# Read the Raycast collection as a catalog

This checkout contains Raycast extensions and shared maintenance scripts. The collection contains many independent package manifests. It is outside the ZernFlow application dependency tree.

```mermaid
flowchart TD
    N0_0["Extension directory"] --> N0_1["Package metadata"] --> N0_2["Ownership script"]
```

## Trace the boundary

The ownership script reads each manifest and keeps fields such as author and contributors. It can map a Raycast name to a repository owner. A contributor record describes maintenance responsibility. It never selects a Zernio workspace.

`extensions/scripts/generate-code-owners.js:34`

```js
async function getExtensions() {
  const extensions = await fs.readdir(extensionsDir);
  return extensions
    .map((extension) => {
      try {
        const packageJSON = require(path.join(extensionsDir, `${extension}/package.json`));
        return {
          extensionFolder: extension,
          name: packageJSON.name,
          author: packageJSON.author,
          owner: packageJSON.owner,
          contributors: packageJSON.contributors,
          pastContributors: packageJSON.pastContributors,
        };
      } catch (err) {
        console.log(`Skipping ${extension}`);
```


`extensions/scripts/generate-code-owners.js:109`

```js
async function formatAuthorName(extension, raycastUsername) {
  if (raycast2github[raycastUsername]) {
    return `@${raycast2github[raycastUsername]}`;
  }
  const ghUsername = await fetchGHUsername(extension, raycastUsername);
  if (!ghUsername) {
    return "";
  }
  raycast2github[raycastUsername] = ghUsername;
  return `@${ghUsername}`;
}
```


```mermaid
flowchart TD
    N0_0["Author metadata"] --> N0_1["Name mapping"] --> N0_2["Owner list"]
```

## What to check

**Key insight** A catalog entry is evidence of packaging. To establish a runtime integration, identify the command implementation and its network client. The catalog maintenance script supplies neither a conversation identifier nor a send operation.

`extensions/scripts/generate-code-owners.js:121`

```js
async function formatOwners(extension) {
  const owners = [...new Set([extension.author, ...(extension.contributors || [])])].filter(
    (x) => !(extension.pastContributors || []).includes(x)
  );
  return (await Promise.all(owners.map((x) => formatAuthorName(extension, x)))).filter(Boolean).join(" ");
}

async function main() {
  const extensions = await getExtensions();

  const longestExtensionNameLength = extensions.reduce(
    (max, extension) => (extension && extension.extensionFolder.length > max ? extension.extensionFolder.length : max),
    0
  );

  const extensionName2Folder = {};
  let CODEOWNERS = "# This file is generated. Do not modify directly.\n\n";
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)
