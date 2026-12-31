# Copy review, batch verification and live URL decisions

## 1. Set the review scope

Identify the brief, editable fields, locked text, intended result, closest existing alternatives and other rows using the same components. Review the rendered text when available. If you only have a draft, label rendering unverified. Preserve effective original copy.

| Copy class | Treatment | Examples |
|---|---|---|
| Fixed | Keep accurate and consistent for the same plan, region, version and date. Escalate conflicts | Prices, limits, required disclosures, UI labels and required fields |
| Reusable | Repeat where helpful, even verbatim | Setup instructions, standard warnings, brand language, comparison table layouts and button text |
| Review per URL | Reconsider against the task. Keep the same result when justified | Title, hero, emphasis, examples, optional sections, decision criteria, weights, FAQ selection and reason to act |

Check consistency with the product, differences that matter to readers, specificity to the subject and relevance to the next decision. A working feature does not excuse misleading copy. Distinct wording does not establish a distinct search task.

## 2. Six diagnostic checks

1. **Purpose.** Say who needs this page, under which conditions, and what it helps them understand or do. Compare that promise to the nearest working alternative. Flag unresolved overlap for URL review.
2. **Swap.** In editable claims, swap the entity along with corresponding industry terms and inputs. If the argument still fits, inspect the conditions, proof and recommendation. A broken name or number alone proves little. Exempt necessary shared text.
3. **Paragraph fit.** Ask why the reader needs this passage here. Keep necessary context. Shorten a generic platform pitch if it crowds out a useful example.
4. **Section necessity.** Would removing an optional section make it harder to choose, avoid an error or finish the task? Keep shared structure that helps comparison. Never reorder sections just to appear different.
5. **Side-by-side review.** Within a page, compare cards, examples and repeated closing claims. Within a family, compare corresponding components. Across related categories, check whether the same pitch displaces task-specific guidance. Then read complete pages in sequence.
6. **Sentence and idea patterns.** Hide names, numbers and outputs in suspect passages. Compare the remaining phrasing and the argument behind it. Reused openings can work. A repeated hook, problem statement and closing promise together may hide what changes for the user. No similarity score, word count, rewrite quota or creative rotation determines acceptance.

## 3. Decide what to change

Read the title and opening together. Can the reader tell which result to expect? Check whether benefits name a concrete obstacle, examples show what to notice, steps explain real choices, FAQs address likely objections and the action fits the promise. Inspect only components that exist.

| Example | Decision |
|---|---|
| Two pages begin with “Upload a recording.” One helps share discussion notes, the other prepares minutes for approval. The opening makes each outcome clear | Keep the shared sentence. Assess independent URL need separately |
| Cards repeat “the ideal choice” after different facts | Remove empty endings or replace one with a verified constraint that changes the decision |
| A series uses the same heading format and three steps. One forced contrast obscures a useful input limit | Edit that line. Keep the working headings and steps |
| A whole block swaps occupations but gives identical advice where procedures differ | Rewrite the block around verified inputs, constraints and outcomes. Keep the layout |
| City pages differ only by place name and send everyone through the same intermediate page | Hold the family for purpose and doorway review. Rewording alone cannot fix it |

Start with the smallest useful edit. Keep the entire original if a rewrite adds no reader benefit. Never invent a customer story to fill an empty slot. If a repeated explanation belongs on a central page, link to it where appropriate and keep essential instructions locally.

## 4. Coordinate production and repairs

- Before drafting, assign each row a task, supporting fields and closest alternatives. Identify shared copy and the owner of each editable field. Do not use the previous row as a fill-in script.
- For existing sets, try a representative problem and a legitimate reuse case first. Compare before and after in context. Carry the method to affected rows without copying the replacement sentence everywhere. Restore clearer, accurate original wording.
- A coordinator reviews the whole batch for overlapping promises, including work produced by separate agents. The solo editor owns this check when working alone. Assign repairs by relevance and evidence. Recheck changed pages, affected neighbors and any shared claims. If shared changes exceed authorization or coverage, leave the shared source intact and report the issue.
- Confirmed absence of comparable pages makes cross-page comparison inapplicable. If siblings exist but cannot be inspected, record the gap and leave that comparison unresolved. A draft can pass local checks without clearing a batch. Release recommendations must exclude rows affected by missing core evidence or unresolved dependencies.

## 5. Investigate live URLs before pruning

Use Search Console page indexing and performance data, site records and product analytics where available. Group URLs by sitemap, folder or template. For example, compare 90 days with a comparable period, adjusting for launch age, seasonality and demand. Distinguish missing data, no impressions and no conversions. A “Crawled - currently not indexed” status or zero impressions triggers investigation, never automatic removal.

Check response codes, indexing directives, selected canonical, rendering, internal links, data freshness, working outputs, intent overlap, backlinks and user journeys. Inspect affected URLs before acting. Record the following as recommendations until authorized.

| Evidence | Decision and follow-up |
|---|---|
| Useful result or important journey with weak visibility | Keep. Diagnose discovery, demand, measurement and intent before editing |
| Valid task but broken template, stale inputs or missing evidence | Repair the cause, verify output and monitor the affected cohort again |
| Multiple URLs substantially duplicate one resource | Choose the preferred version. For retained equivalents, align canonical signals, internal links and sitemaps. Use a permanent redirect only for a genuinely equivalent replacement when retiring a URL |
| A working navigation or filter page must remain accessible but should be excluded from search | Consider `noindex` and omit it from the search sitemap. Allow crawling so the directive can be read. Do not use it to select a canonical or as a crawl-budget shortcut |
| Obsolete resource with no remaining user need and no equivalent replacement | Check incoming links and dependencies. If removal is approved, return an appropriate `404` or `410` and remove stale internal links and sitemap entries |

For any approved change, retain the affected URL list, previous state and rollback route. Test status, rendered directives, canonical targets, links and user paths after release. Recheck search reports after recrawling. Report pending verification separately.
