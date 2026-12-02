---
name: local_hybrid_search
description: |
  Build and evaluate local hybrid search: measure a pure-cosine baseline on known-fact queries first, then add a lexical signal (BM25 over character bigrams of title plus text) and compare both methods on the same query set with recorded weights. Use when setting up or tuning local document search.
---

# Local Hybrid Search

## Measure the baseline before you trust dense search

- Build a small set of known fact queries before you choose a ranking method, and record the expected source for each query.

- Run pure cosine search first and record how many queries place the expected source in the top three results.

- Add a lexical signal when pure cosine misses single facts, and rerun the same queries so the two methods share one measurement.

- Use a hybrid score that combines normalised cosine with normalised BM25 over character bigrams of title plus text, and record the weights you used.

- Keep the pure cosine option available so a later run can reproduce the baseline comparison.

- Treat a compact summary that covers many topics as a known weak case, because its chunks have low specificity on both signals.

## Cap and clean the corpus before you embed it

- List the whole source inventory first, and exclude whole backup trees that hold machine backups rather than documents.

- Cap the indexed text per file, and record the cap in the index metadata and in the ingest script.

- Check the chunk share per file after ingestion, and cap or split any file that dominates the index before you trust the ranking.

- Exclude health named files and folders by name alone, and do not open their contents to decide whether they belong in the index.

- Index each exact duplicate once, keep the first file metadata, and log the other files as duplicates of it.

- Make ingestion resumable with per batch commits and a vector cache, so a killed run continues where it stopped.

- Back off and retry on rate limit errors with lower parallelism, and record any file that stays permanently unextractable.

- Use chunks of about 800 characters with about 100 characters of overlap, split on paragraph boundaries where possible, and keep source title, path or link, modified time and chunk index with each chunk.

- Record the embedding model name and dimension you used, and keep the inference local when the corpus holds personal material.

## Dedupe results and fix the naming and precedence rules

- Return at most one chunk per file in a search result, keeping the best scoring chunk for that file.

- Verify that a request for five results returns five distinct files, and fix the ranking when one file fills several slots.

- Name new memory files with date, title and author, and apply the naming rule to new files only without renaming existing files.

- Treat a newer Markdown record as correct when it conflicts with an older JSON record, and record that precedence rule in the writing guide.

- Keep the older JSON in the corpus while it still covers principles that the newer records do not yet cover, and revisit that choice after migration.

## Publish a read only search server safely

- Expose only a search tool on the published server, and keep writing to the direct folder route rather than adding a write tool to the server.

- Sync folder additions into the index on a fixed interval, and verify a newly added file becomes searchable after the next sync.

- Expect some clients to need OAuth rather than a static bearer token, and test the client that will actually connect before you declare the server ready.

- Allow the host form the public proxy actually sends, including a host with no port number, and verify search through that exact form.

- Keep token hashes only on the server, keep the user owned passphrase file unread, and publish only the search server while home control services stay private.

## Finding tools and references

- Check the agent's available tools, installed skills, and official documentation for the task.
- If the task requires an integration and none is available, look for a maintained API or MCP server and follow the host environment's setup instructions. If setup is unavailable, use the inputs and tools you have for the steps they support and report any checks you could not perform.

## Alternatives for better results

- Split a compact summary into topical records when its chunks keep losing to more specific sources.

- Add a linked index record with consistent titles when retrieval still misses a note that exists in the corpus.

- Narrow the corpus to the folders that hold the answer before you enlarge the index or change the model.
