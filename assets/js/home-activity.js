(function () {
  "use strict";

  var HOUR = 60 * 60 * 1000;
  var DAY = 24 * HOUR;
  var WEEK = 7 * DAY;
  var MAX_ONGOING = 3;

  function getNow() {
    return new Date();
  }

  function parseEvents(list) {
    return (list || []).map(function (event) {
      return {
        start: new Date(event.start),
        end: new Date(event.end || event.start),
        title: event.title || "",
        url: event.url || "",
        note: event.note || ""
      };
    }).filter(function (event) {
      return !isNaN(event.start) && !isNaN(event.end);
    });
  }

  function pad(n) {
    return n < 10 ? "0" + n : String(n);
  }

  function partsInZone(date, locale, timeZone) {
    var fmt = new Intl.DateTimeFormat(locale, {
      timeZone: timeZone,
      weekday: "long",
      day: "numeric",
      month: "short",
      hour: "2-digit",
      minute: "2-digit",
      hour12: false
    });
    var out = { weekday: "", day: "", month: "", hour: "", minute: "" };
    fmt.formatToParts(date).forEach(function (part) {
      if (part.type in out) out[part.type] = part.value;
    });
    return out;
  }

  function timeWithUtc(date, locale) {
    var local = partsInZone(date, locale);
    var utc = partsInZone(date, "en-GB", "UTC");
    return pad(Number(local.hour)) + ":" + pad(Number(local.minute)) +
      " (" + pad(Number(utc.hour)) + ":" + pad(Number(utc.minute)) + " UTC)";
  }

  function sameLocalDay(a, b) {
    return a.getFullYear() === b.getFullYear() &&
      a.getMonth() === b.getMonth() &&
      a.getDate() === b.getDate();
  }

  function startOfLocalDay(date) {
    return new Date(date.getFullYear(), date.getMonth(), date.getDate());
  }

  function relativeDay(date, now, locale) {
    var diff = Math.round((startOfLocalDay(date) - startOfLocalDay(now)) / DAY);
    if (diff === 0) return locale === "sv" ? "i dag" : "today";
    if (diff === 1) return locale === "sv" ? "i morgon" : "tomorrow";
    var p = partsInZone(date, locale === "sv" ? "sv-SE" : "en-GB");
    var month = p.month.replace(/\.$/, "");
    return p.weekday + " " + p.day + " " + month;
  }

  function weekdayDate(date, locale) {
    var p = partsInZone(date, locale === "sv" ? "sv-SE" : "en-GB");
    return p.weekday + " " + p.day + " " + p.month.replace(/\.$/, "");
  }

  function titleHtml(event) {
    var text = escapeHtml(event.title);
    if (event.url) {
      return '<a class="home-activity-link" href="' + escapeAttr(event.url) + '">' + text + "</a>";
    }
    return text;
  }

  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function escapeAttr(value) {
    return escapeHtml(value).replace(/'/g, "&#39;");
  }

  function endsLabel(event, now, locale) {
    var sv = locale === "sv";
    var time = timeWithUtc(event.end, locale);
    if (sameLocalDay(event.start, event.end)) {
      return (sv ? "slutar " : "ends ") + time;
    }
    return (sv ? "slutar " : "ends ") + weekdayDate(event.end, locale) + " " + time;
  }

  function render(root, data, now) {
    var locale = data.locale === "en" ? "en" : "sv";
    var events = parseEvents(data.events);
    var live = root.querySelector(".home-activity-live");
    if (!live) return;

    var ongoing = events
      .filter(function (event) { return event.start <= now && now < event.end; })
      .sort(function (a, b) { return a.end - b.end; })
      .slice(0, MAX_ONGOING);

    var html = "";
    if (ongoing.length) {
      html += '<div class="home-activity-header">';
      html += '<h2 class="home-activity-heading" id="home-activity-title">';
      html += '<span class="home-activity-badge">' + (locale === "sv" ? "Pågår nu" : "On now") + "</span>";
      html += "</h2></div>";
      html += '<ul class="home-activity-list">';
      ongoing.forEach(function (event) {
        html += "<li>";
        html += '<p class="home-activity-item-title">' + titleHtml(event) + "</p>";
        if (event.note) html += '<p class="home-activity-note">' + escapeHtml(event.note) + "</p>";
        html += '<p class="home-activity-when">' + escapeHtml(endsLabel(event, now, locale)) + "</p>";
        html += "</li>";
      });
      html += "</ul>";
    } else {
      var upcoming = events
        .filter(function (event) { return event.start > now && event.start - now <= WEEK; })
        .sort(function (a, b) { return a.start - b.start; });
      if (!upcoming.length) {
        if (!root.hidden) {
          live.innerHTML = "";
          root.hidden = true;
        }
        return;
      }
      var next = upcoming[0];
      html += '<h2 class="home-activity-heading" id="home-activity-title">';
      html += (locale === "sv" ? "Härnäst i kalendern: " : "Next on the calendar: ") + titleHtml(next);
      html += "</h2>";
      html += '<p class="home-activity-when">' +
        escapeHtml(relativeDay(next.start, now, locale) + " " + timeWithUtc(next.start, locale)) +
        "</p>";
      if (next.note) html += '<p class="home-activity-note">' + escapeHtml(next.note) + "</p>";
    }

    if (data.calendar) {
      html += '<p class="home-activity-more"><a href="' + escapeAttr(data.calendar) + '">' +
        (locale === "sv" ? "Hela kalendern" : "Full calendar") +
        "</a></p>";
    }

    if (live.getAttribute("data-rendered") !== html) {
      live.innerHTML = html;
      live.setAttribute("data-rendered", html);
    }
    root.hidden = false;
    root.setAttribute("aria-labelledby", "home-activity-title");
  }

  function init(root) {
    var node = root.querySelector("[data-home-activity-data]");
    if (!node) return;
    var data;
    try {
      data = JSON.parse(node.textContent);
    } catch (err) {
      return;
    }
    if (!data || !data.events || !data.events.length) return;

    function tick() {
      render(root, data, getNow());
    }
    tick();
    setInterval(tick, 60 * 1000);
  }

  document.querySelectorAll("[data-home-activity]").forEach(init);
})();
