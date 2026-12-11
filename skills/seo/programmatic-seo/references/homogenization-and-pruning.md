# Anti-Templating, Batch Review, and GSC Pruning

## 1. Consistency vs. Differentiation Boundary

Do not rewrite legitimate shared facts merely to lower raw text similarity. Keep contract elements consistent while differentiating page-specific value:

| Layer | Keep Consistent (Contract Reuse) | Differentiate Per URL (Mandatory) |
|---|---|---|
| **Facts** | Verified product capabilities, pricing, limits, source rules | Selection of facts relevant to this URL's specific task |
| **Structure** | Required modules, data schemas, card/table contracts | Optional sections, section order, depth, and evaluation weights |
| **Brand & UI** | Product terminology, fixed UI labels, legal/trust disclosures | H1, Hero value framing, and audience-specific language |
| **Content & Proof** | Shared disclaimers and methodology notes | Core thesis, scenarios, objections, FAQs, evidence, and CTA rationale |

## 2. Five Operational Anti-Templating Tests

1. **Page Existence Test**: before generating, write a one-sentence internal check—*who* this URL serves, *when*, *what distinct problem* it solves, and *what unique information* sibling pages lack. If unclear, merge, reposition, or cancel instead of padding text.
2. **Swap Test**: swap the primary entity, city, or product name inside unique slots (H1, Hero, core claims, key scenarios, primary FAQs, conclusion). If the copy still holds unchanged, it lacks page-specific substance. Do not apply this test to shared legal disclosures or fixed product specs.
3. **Paragraph Belonging Test**: ask why a paragraph belongs on *this* URL rather than the homepage, category hub, or a sibling page; delete, move, or rewrite if unanswerable.
4. **Structural Necessity Test**: check every optional section—does the user need it for this task, or was it copied mechanically from the previous template?
5. **Horizontal Batch Review**: compare same-batch and adjacent URLs side by side across H1/H2 order, openings/closings, evaluation criteria (e.g., vary comparison axes by user decision rather than reusing `price / features / ease of use / support` everywhere), examples, and CTA reasoning.
   - **Multi-agent rule**: when generating in parallel, individual page checks passing does *not* pass the batch—run a coordinator horizontal pass across outputs.
   - **Ban synthetic variation**: never cycle synonym lists or Spintax phrase variants to disguise identical claims.

## 3. Remediating Already-Published Homogenized Pages

Audit existing pages across three scopes: **within a single page** (repeated evaluative closings across cards), **within a category** (cloned middle sections or swapped numbers), and **across categories** (identical platform/value boilerplate).

- Replace generic evaluative endings (*"X is the ideal choice for Y"*) with functional specifics (constraints, bottlenecks solved, and failure modes).
- Replace anonymous boilerplate vignettes with verified Tier 1–3 product outputs or named customer evidence.
- Consolidate duplicated platform narratives onto their canonical product page and link to them cleanly.

## 4. GSC Monitoring and Pruning Matrix (90-Day Window)

Monitor Page Indexing (`Crawled - currently not indexed` vs. submitted/indexed) using sub-sitemap or subfolder regex filters. Triage low-performing URLs systematically:

| Signal Profile (90-Day Window) | Decision | Execution |
|---|---|---|
| Indexed, driving impressions, clicks, conversions, or essential journey traffic | **Keep & iterate** | Refresh data; strengthen internal links and information gain |
| Needed for UX/navigation/filters, but zero organic impressions or duplicate intent | **`noindex, follow`** | Remove from XML sitemap; preserve user paths |
| Obsolete, unindexed thin variations, zero impressions, no backlinks or user need | **Remove (`404`/`410`)** | Drop from sitemap & links; use `301` only if a true equivalent target exists |
