(function () {
  "use strict";

  function parseWpm(value) {
    return String(value || "")
      .split(/\s+/)
      .map(function (n) { return parseInt(n, 10); })
      .filter(function (n) { return n > 0; });
  }

  function countLabel(n, locale) {
    if (locale === "sv") {
      return n === 1 ? "1 film" : n + " filmer";
    }
    return n === 1 ? "1 video" : n + " videos";
  }

  function init(root) {
    var toolbar = root.querySelector("[data-yt-toolbar]");
    var countEl = root.querySelector("[data-yt-count]");
    var emptyEl = root.querySelector("[data-yt-empty]");
    var sortEl = root.querySelector("[data-yt-sort]");
    var items = Array.prototype.slice.call(root.querySelectorAll("[data-yt-item]"));
    var groups = Array.prototype.slice.call(root.querySelectorAll("[data-yt-group]"));
    if (!toolbar || !items.length) return;

    var locale = root.getAttribute("data-yt-locale") || "sv";
    var state = { lang: "", wpm: "", sort: "date" };

    function readUrl() {
      var params = new URLSearchParams(window.location.search);
      var lang = params.get("lang") || "";
      var wpm = params.get("wpm") || "";
      var sort = params.get("sort") || "date";
      if (lang !== "sv" && lang !== "en") lang = "";
      if (wpm && !/^\d+$/.test(wpm)) wpm = "";
      if (sort !== "wpm" && sort !== "wpm-desc") sort = "date";
      state = { lang: lang, wpm: wpm, sort: sort };
    }

    function writeUrl() {
      var params = new URLSearchParams(window.location.search);
      ["lang", "wpm", "sort"].forEach(function (key) {
        params.delete(key);
      });
      if (state.lang) params.set("lang", state.lang);
      if (state.wpm) params.set("wpm", state.wpm);
      if (state.sort && state.sort !== "date") params.set("sort", state.sort);
      var query = params.toString();
      var url = window.location.pathname + (query ? "?" + query : "") + window.location.hash;
      var current = window.location.pathname + window.location.search + window.location.hash;
      if (url !== current) {
        history.replaceState(null, "", url);
      }
    }

    function syncControls() {
      toolbar.querySelectorAll("[data-yt-filter]").forEach(function (btn) {
        var key = btn.getAttribute("data-yt-filter");
        var value = btn.getAttribute("data-yt-value") || "";
        var on = state[key] === value;
        btn.setAttribute("aria-pressed", on ? "true" : "false");
      });
      if (sortEl) sortEl.value = state.sort;
    }

    function compareItems(a, b) {
      if (state.sort === "wpm" || state.sort === "wpm-desc") {
        var av = parseInt(a.getAttribute("data-wpm-min"), 10) || 0;
        var bv = parseInt(b.getAttribute("data-wpm-min"), 10) || 0;
        if (av !== bv) return state.sort === "wpm" ? av - bv : bv - av;
      }
      var ad = a.getAttribute("data-date") || "";
      var bd = b.getAttribute("data-date") || "";
      if (ad !== bd) return ad < bd ? 1 : -1;
      return (parseInt(a.getAttribute("data-index"), 10) || 0) -
        (parseInt(b.getAttribute("data-index"), 10) || 0);
    }

    function apply() {
      var visible = 0;
      items.forEach(function (item) {
        var ok = true;
        if (state.lang && item.getAttribute("data-lang") !== state.lang) ok = false;
        if (ok && state.wpm) {
          var speeds = parseWpm(item.getAttribute("data-wpm"));
          ok = speeds.indexOf(parseInt(state.wpm, 10)) !== -1;
        }
        item.hidden = !ok;
        if (ok) visible += 1;
      });

      groups.forEach(function (group) {
        var list = group.querySelector(".yt-list");
        var visibleItems = Array.prototype.slice.call(group.querySelectorAll("[data-yt-item]"))
          .filter(function (item) { return !item.hidden; })
          .sort(compareItems);
        visibleItems.forEach(function (item) { list.appendChild(item); });
        group.hidden = visibleItems.length === 0;
      });

      if (countEl) countEl.textContent = countLabel(visible, locale);
      if (emptyEl) emptyEl.hidden = visible !== 0;
    }

    toolbar.addEventListener("click", function (event) {
      var btn = event.target.closest("[data-yt-filter]");
      if (!btn || !toolbar.contains(btn)) return;
      var key = btn.getAttribute("data-yt-filter");
      var value = btn.getAttribute("data-yt-value") || "";
      if (!key) return;
      state[key] = value;
      writeUrl();
      syncControls();
      apply();
    });

    if (sortEl) {
      sortEl.addEventListener("change", function () {
        var value = sortEl.value;
        state.sort = (value === "wpm" || value === "wpm-desc") ? value : "date";
        writeUrl();
        apply();
      });
    }

    window.addEventListener("popstate", function () {
      readUrl();
      syncControls();
      apply();
    });

    readUrl();
    syncControls();
    apply();
    toolbar.hidden = false;
    root.classList.add("yt-js");
  }

  document.querySelectorAll("[data-yt-library]").forEach(init);
})();
