// On-page filter for these unlisted pages, which are not in the site search.
// Add <div id="page-filter"></div> where the box should appear. A section runs
// from one h2/h3 to the next; content above the first h2 is always visible.
document.addEventListener("DOMContentLoaded", function () {
  var mount = document.getElementById("page-filter");
  var article = mount && mount.closest("article");
  if (!article) return;

  var sections = [];
  var parent = null;
  var current = null;
  Array.from(article.children).forEach(function (el) {
    if (el.tagName === "H2" || (el.tagName === "H3" && parent)) {
      current = { heading: el, els: [], parent: el.tagName === "H3" ? parent : null };
      if (el.tagName === "H2") parent = current;
      sections.push(current);
    }
    if (current && el.tagName !== "SCRIPT") current.els.push(el);
  });
  sections.forEach(function (s) {
    s.text = s.els.map(function (el) { return el.textContent; }).join(" ").toLowerCase();
    s.title = s.heading.textContent.toLowerCase();
  });

  var label = document.createElement("label");
  label.htmlFor = "page-filter-input";
  label.textContent = "Filter this page";
  label.style.cssText = "display:block;font-weight:700";
  var input = document.createElement("input");
  input.type = "search";
  input.id = "page-filter-input";
  input.placeholder = "For example: client secret";
  input.style.cssText =
    "width:100%;max-width:30rem;padding:.5rem .6rem;font:inherit;color:inherit;" +
    "background:transparent;border:1px solid currentColor;border-radius:.2rem";
  var status = document.createElement("p");
  status.setAttribute("role", "status");
  mount.append(label, input, status);

  var details = Array.from(article.querySelectorAll("details"));
  var wasOpen = null;

  function apply() {
    var words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    function matches(text) {
      return words.every(function (w) { return text.indexOf(w) !== -1; });
    }

    // Remember which blocks the reader had open, and restore them afterwards.
    if (words.length && !wasOpen) wasOpen = details.map(function (d) { return d.open; });
    if (!words.length && wasOpen) {
      details.forEach(function (d, i) { d.open = wasOpen[i]; });
      wasOpen = null;
    }

    var count = 0;
    sections.forEach(function (s) {
      // A match on a main heading shows everything below it.
      s.show = matches(s.text) || Boolean(s.parent && matches(s.parent.title));
      if (s.show) count++;
    });
    sections.forEach(function (s) {
      // Keep the main heading visible above a matching subsection.
      var headingOnly = !s.show && sections.some(function (c) { return c.parent === s && c.show; });
      s.els.forEach(function (el) {
        el.style.display = s.show || (headingOnly && el === s.heading) ? "" : "none";
      });
    });
    if (words.length) {
      details.forEach(function (d, i) {
        d.open = matches(d.textContent.toLowerCase()) || wasOpen[i];
      });
    }
    status.textContent = !words.length ? "" :
      count ? count + (count === 1 ? " matching section" : " matching sections") :
      "No matching sections. Try another word, or clear the filter.";
  }

  input.addEventListener("input", apply);
  // Links to a section must work even when the filter has hidden it.
  article.addEventListener("click", function (e) {
    if (e.target.closest('a[href^="#"]') && input.value) {
      input.value = "";
      apply();
    }
  });
});
