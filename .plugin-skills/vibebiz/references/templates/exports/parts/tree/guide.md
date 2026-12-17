# Part guide: tree

Block `tree`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `root` (required), `children` (required, labelled): `{label, ref, to_ref, text, highlight, operator, excluded, children}`, up to 3 levels below the root.
- `operator`: `×` | `+` | `=`; `excluded: true` dims an out-of-scope branch.
- `title`.

## Variants

none

## Use when

Slide 3: the driver tree with the driver the idea moves `highlight`ed; issue trees; a North Star metric over its inputs.

Framework map: `driver-tree` (hero-full), `issue-tree` (hero-full), `north-star-metric` (top-kpi-strip).

## Fallback

No root or an unlabelled child is `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "tree", "root": "Doanh thu khách cũ", "children": [{"label": "Số khách quay lại", "ref": "N-01", "operator": "×", "highlight": true}, {"label": "Giá trị mỗi đơn", "ref": "N-95"}]}
```
