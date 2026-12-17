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

  // ---- 3. Tree block (recursive 1-3 levels, operator, excluded) ----

  function w3TreeHasMulti(kids) {
    return kids.some(function (k) {
      return arr(k.children).filter(isObj).length > 0 || !!k.operator || k.excluded === true;
    });
  }

  function w3TreeOpBadge(op, cls) {
    var s = str(op);
    if (s !== "×" && s !== "+" && s !== "=") return null;
    return el("span", cls || "vb-tree-op", s);
  }

  register("tree", function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var kids = arr(b.children).filter(isObj);

    if (ctx.role === "doc") {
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
    }

    var isMulti = !!b.operator || w3TreeHasMulti(kids);
    if (!isMulti) {
      var fig = el("figure", "tree");
      addNote(fig, blockTitle(b));
      var root = el("div", "tree-root");
      if (b.root) root.appendChild(richText(b.root, ctx)); else root.appendChild(gapBadge());
      fig.appendChild(root);
      var row = el("div", "tree-kids");
      kids.forEach(function (k) {
        var node = el("div", "tree-node" + (k.highlight === true ? " is-hl" : ""));
        node.appendChild(el("div", "tree-label", str(k.label)));
        node.appendChild(treeValue(k, ctx));
        row.appendChild(node);
      });
      fig.appendChild(row);
      if (b.source) addNote(fig, sourceNote(b.source, [], ctx));
      return fig;
    }

    var mFig = el("figure", "tree vb-tree-multi");
    addNote(mFig, blockTitle(b));
    var mRoot = el("div", "tree-root");
    if (b.root) mRoot.appendChild(richText(b.root, ctx)); else mRoot.appendChild(gapBadge());
    mFig.appendChild(mRoot);

    function buildTreeCard(k, hasSub) {
      var isExcl = k.excluded === true;
      var card = el("div", "tree-node vb-tree-node" + (k.highlight === true && !isExcl ? " is-hl" : "") + (isExcl ? " is-excluded" : ""));
      var head = el("div", "vb-tree-node-head");
      head.appendChild(el("div", "tree-label", str(k.label)));
      if (isExcl) head.appendChild(el("span", "vb-tree-excl-tag", "(" + w3t("loại trừ", "excluded") + ")"));
      card.appendChild(head);
      if (k.ref || k.text || !hasSub) {
        card.appendChild(treeValue(k, ctx));
      }
      return card;
    }

    function renderSubList(subKids, depth) {
      var subWrap = el("div", "vb-tree-sub is-d" + String(depth));
      subKids.forEach(function (sk) {
        var nested = depth < 3 ? arr(sk.children).filter(isObj) : [];
        var item = el("div", "vb-tree-sub-branch");
        item.appendChild(buildTreeCard(sk, nested.length > 0));
        if (nested.length) {
          var subOp = w3TreeOpBadge(sk.operator, "vb-tree-op is-sub");
          if (subOp) item.appendChild(subOp);
          item.appendChild(renderSubList(nested, depth + 1));
        }
        subWrap.appendChild(item);
      });
      return subWrap;
    }

    var topRow = el("div", "tree-kids vb-tree-level is-d1");
    // Excluded branches sit outside the equation, in their own row after it.
    var outRow = null;
    kids.forEach(function (k) {
      if (k.excluded !== true) return;
      if (!outRow) {
        outRow = el("div", "vb-tree-out");
        outRow.appendChild(el("div", "vb-tree-out-label", w3t("Ngoài phép tính", "Outside the equation")));
      }
      var exKids = arr(k.children).filter(isObj);
      var exBranch = el("div", "vb-tree-branch");
      exBranch.appendChild(buildTreeCard(k, exKids.length > 0));
      if (exKids.length) {
        var exOp = w3TreeOpBadge(k.operator, "vb-tree-op is-sub");
        if (exOp) {
          var exOpRow = el("div", "vb-tree-op-row is-sub");
          exOpRow.appendChild(exOp);
          exBranch.appendChild(exOpRow);
        }
        exBranch.appendChild(renderSubList(exKids, 2));
      }
      outRow.appendChild(exBranch);
    });
    var inKids = kids.filter(function (k) { return k.excluded !== true; });
    inKids.forEach(function (k, i) {
      var d2Kids = arr(k.children).filter(isObj);
      var branch = el("div", "vb-tree-branch");
      var card = buildTreeCard(k, d2Kids.length > 0);
      // The root's operator (contract 005 §5.3) sits in a circle between two children, only when the data
      // names one: "root = a × b × c" reads across the row.
      var between = i < inKids.length - 1 ? w3TreeOpBadge(b.operator, "vb-tree-op is-between") : null;
      if (between) {
        card.appendChild(between);
      }
      branch.appendChild(card);
      if (d2Kids.length) {
        var op = w3TreeOpBadge(k.operator, "vb-tree-op is-sub");
        if (op) {
          var subOpRow = el("div", "vb-tree-op-row is-sub");
          subOpRow.appendChild(op);
          branch.appendChild(subOpRow);
        }
        branch.appendChild(renderSubList(d2Kids, 2));
      }
      topRow.appendChild(branch);
    });
    mFig.appendChild(topRow);
    if (outRow) mFig.appendChild(outRow);
    if (b.source) addNote(mFig, sourceNote(b.source, [], ctx));
    return mFig;
  });
