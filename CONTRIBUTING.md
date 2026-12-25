# Write for Hack Different

Create a file such as `articles/reading-a-device-tree.md` in a branch and open a pull request against main. Use lowercase letters, numbers and single hyphens in the filename. The filename becomes the page URL. Keep it stable for revisions.

Start with a plain title of up to 120 characters and a blank line. Write your article in UTF-8 Markdown, up to 128 KiB. Use HTTPS links to credit your sources. Raw HTML displays as text. Images are disabled. Code examples belong in fenced code blocks.

```md
# How to read a device identifier

By Your Name

Describe the identifier, then show a concrete example and link the source.
```

Run `node .github/check-articles.mjs` or let the pull request check run. Only submit material you can publish publicly. Merging the source makes your article eligible for the next website publishing PR. A maintainer reviews the generated pages before release. Correct an article by editing its original file.

# Add reference data

Structured knowledge about the Android platform lives in `_data/` as YAML, laid out like [apple-knowledge](https://github.com/hack-different/apple-knowledge/tree/main/_data). Put one subject in each file, named in lowercase snake case, such as `_data/system_services.yaml`. Keep `_data` flat and use the `.yaml` extension.

Each file holds a single YAML document. It opens with a `metadata` block, followed by one top-level key for each collection that block names:

```yaml
---
metadata:
  description: Binder services registered with servicemanager by system_server
  credits:
  - your-github-login
  sources:
  - https://cs.android.com/android/platform/superproject/main/+/main:frameworks/base/services/java/com/android/server/SystemServer.java
  collections:
  - services
services:
  activity:
    description: Manages activities, processes and the task stack
    class: com.android.server.am.ActivityManagerService
    aidl: android.app.IActivityManager
```

- `description` is a non-empty sentence about the file.
- `credits` lists contributors by GitHub login.
- `collections` names every top-level key after `metadata`, and nothing else.
- `sources` is optional and lists HTTPS links to where the facts come from. Prefer AOSP code search or source.android.com, ideally pinned to a tag or release.
- Each collection is a mapping keyed by name, or a list. Use lowercase snake case for collection names and field names. Use the identifier AOSP itself uses as the key, such as a service name, partition name or property.
- Repeat no key within a mapping. Leave out a field rather than writing an empty value.
- Note the Android version a fact applies to, using fields such as `introduced` and `removed` with an API level.

Run `pip install pyyaml` once, then `python3 -m unittest`. The pull request check runs the same tests. Content adapted from the Android Open Source Project is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) or Apache 2.0, so credit it in `sources`.
