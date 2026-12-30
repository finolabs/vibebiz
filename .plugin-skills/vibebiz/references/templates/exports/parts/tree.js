  // vibebiz part: tree

  function treeValue(k, ctx) {
    var box = el("span", "tree-value" + (k.ref ? " is-fig" : ""));
    if (k.ref && k.text) {
      // A node whose figure belongs to a driver (UI round 4): the driver and its figures on their own line,
      // "Tỷ lệ quay lại 18% → 24%", so the node's own label does not read as owning the percentage.
      var a = useFig(ctx, str(k.ref)), z = k.to_ref ? useFig(ctx, str(k.to_ref)) : null;
      box.className = "tree-value tree-driver";
      box.appendChild(richText(k.text, ctx));
      var fv = el("span", "tree-driver-fig", a ? figText(a, true) + (k.to_ref ? " → " + (z ? figText(z, true) : "?") : "") : "?");
      fv.setAttribute("data-figure", str(k.ref) + (k.to_ref ? " " + str(k.to_ref) : ""));
      box.appendChild(document.createTextNode(" "));
      box.appendChild(fv);
      if (!a || (k.to_ref && !z)) box.appendChild(el("span", "missing", t("missingFigure", { id: a ? str(k.to_ref) : str(k.ref) })));
      if (itemEstimate(k)) box.appendChild(estimateBadge());
    } else if (k.ref) {
      box.appendChild(itemValue(k, ctx, null, true));
      if (itemEstimate(k)) box.appendChild(estimateBadge());
    } else if (k.text) {
      box.appendChild(richText(k.text, ctx));
    } else {
      box.appendChild(gapBadge());
    }
    return box;
  }

  function w3TreeOpBadge(op, cls) {
    var s = str(op);
    if (s !== "×" && s !== "+" && s !== "=") return null;
    return el("span", cls || "vb-tree-op", s);
  }

  register("tree", function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var kids = arr(b.children).filter(isObj);

    var wrap = el("div", "tree-doc vb-tree-doc");
    addNote(wrap, blockTitle(b, "block-title"));
    var ul = el("ul", "list");
    var rootLi = el("li");
    var rootStrong = el("strong");
    if (b.root) rootStrong.appendChild(richText(b.root, ctx));
    rootLi.appendChild(b.root ? rootStrong : gapBadge());
    var rootOp = w3TreeOpBadge(b.operator, "vb-tree-op-inline");
    if (rootOp) {
      rootLi.appendChild(document.createTextNode(" "));
      rootLi.appendChild(rootOp);
    }

    function renderDocKids(list, depth) {
      var sub = el("ul", "list vb-tree-doc-list");
      list.forEach(function (k) {
        var subKids = depth < 3 ? arr(k.children).filter(isObj) : [];
        var isExcl = k.excluded === true;
        var item = el("li", "vb-tree-doc-item" + (isExcl ? " is-excluded" : ""));
        var labSpan = el("span", "vb-tree-doc-label", str(k.label));
        item.appendChild(labSpan);
        if (k.ref || k.text || !subKids.length) {
          item.appendChild(document.createTextNode(": "));
          item.appendChild(treeValue(k, ctx));
        }
        if (isExcl) {
          item.appendChild(document.createTextNode(" "));
          item.appendChild(el("span", "vb-tree-excl-note", "(" + w3t("loại trừ", "excluded") + ")"));
        }
        var opBadge = subKids.length ? w3TreeOpBadge(k.operator, "vb-tree-op-inline") : null;
        if (opBadge) {
          item.appendChild(document.createTextNode(" "));
          item.appendChild(opBadge);
        }
        if (subKids.length) {
          item.appendChild(renderDocKids(subKids, depth + 1));
        }
        sub.appendChild(item);
      });
      return sub;
    }

    // Excluded top-level branches leave the equation's list and follow it under "Ngoài phép tính", as on
    // the board, so they never read as a third operand (UI round 4).
    var inKids = kids.filter(function (k) { return k.excluded !== true; });
    var outKids = kids.filter(function (k) { return k.excluded === true; });
    if (inKids.length) rootLi.appendChild(renderDocKids(inKids, 1));
    ul.appendChild(rootLi);
    wrap.appendChild(ul);
    if (outKids.length) {
      var outDoc = el("div", "vb-tree-out-doc");
      outDoc.appendChild(el("div", "vb-tree-out-label", w3t("Ngoài phép tính", "Outside the equation")));
      outDoc.appendChild(renderDocKids(outKids, 1));
      wrap.appendChild(outDoc);
    }
    if (b.source) addNote(wrap, sourceNote(b.source, [], ctx));
    return wrap;
  });
