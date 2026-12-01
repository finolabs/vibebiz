# Follow-ups after release 0.1.11: spec 005 rich export layouts

Status: deferred to spec 007 (template foundation). Owner's stop rule, 02/12/2026: after review round 20, a finding blocks spec 005 only if it is a regression against `13c830b` or a violation of a spec 005 functional requirement. Everything below is neither. These are polish ideas, edge cases of mechanisms added in review rounds 16–20, and Low review rows. Each line names the review row it came from so spec 007 can trace it.

## Mechanisms reworked after round 20

Round 20 added three mechanisms, and its re-review found Medium regressions in them. They were reverted (`ce0bee4`) and then re-implemented simply on the branch `005-followups-cafe`, which a review approved with Low rows only:

- scatter bubbles stay distinct above a fixed floor;
- the hub keeps its value line when the summary is cut;
- desktop slope mixed periods are mapped in the caption (its two-fixed-line labels were later reverted, S21-1).

What is left for spec 007:

- **Scatter bubble sizes** (N19-4, S19-3). Areas are not exactly proportional near the floor. A redesign could keep true proportions and add a numeric size key when the plot cannot show the range.
- **Hub centre value line** (N19-1, S-FINAL-3). Tracking the centre token's own span through the wrap without changing line lengths would replace today's text checks. The owner's rule from 01/12/2026 stays the necessary condition.
- **Desktop slope labels** (N16-5; trial review L1–L3; S21-1). The two-fixed-line labels cut names at 24 characters, so two names sharing their first 23 read the same; the final security review rated that a regression against `13c830b`, and the start label went back to the baseline "name · value" wrap. Mixed periods stay mapped in the caption. A redesign should measure label heights before spacing rows and never cut a value or make two names collide.

## Code and security Low rows

- N16-7: the documented Gantt `decision` "\n" line break collapses on the board. Reuse the decision-line renderer for Gantt and steps, or scope the doc to the plain timeline.
- N16-8: the tech caption repeats dates already shown in slope headings and beside bullet values.
- S-FINAL-2: the mixed-row provenance check finds columns by their displayed heading. A series named "Source" can be taken for a provenance column. Mark provenance headers in the renderer instead.
- V3: radar ring tick labels sit close to the polygon stroke near the top axis.

## UI review Low rows (board)

- **Phone charts.** Funnel leaders point into empty space. Range and ranked bars keep unused label gutters. Slope and bullet marks rely on order and colour to match their cards. The phone scatter key sits below the cards, away from the plot.
- **Wrapping.** Some desktop chart labels break awkwardly (waterfall, funnel, ranked bars, Pareto). The radar table period splits at the hyphen. Slope labels leave a separator before a wrapped value.
- **Hierarchy.** Shared source lines repeat in-block and in the footer. Side-by-side w1 charts are equal in size, with 9–10 px segment labels. The w3 inventory KPI that the subtitle names is visually subdued.
- **Spacing and chips.**
  - Desktop appendix lists sit low.
  - Lone or detached "Chưa làm rõ" chips appear.
  - The third w1 stage header sits slightly lower than the others.
  - Slide 00 padding differs.
  - The example phone's last KPI sits alone in a half-width row.
  - Phone cards keep empty fields, and range rows are inconsistent.
- **Example legend.** The "Vượt chi phí thí điểm" swatch matches "Cơ sở", and the values sit far from their bars.
- **Trace page.** Estimate counts sit on hatching. The example and w1 desktop matrices pack their rows tightly despite space below.
- **Capture.** The r16 desktop slide-00 crops are shifted 7 px. This is a capture-script artifact, not a template defect.

## Pending the owner (not review findings)

- `data-model.md` §7 item 8: legacy example visual changes.
- `data-model.md` §7 item 9: `mirror_of`.
- The gauge legend checkpoint.
- A schema field for the pillar metric name.
