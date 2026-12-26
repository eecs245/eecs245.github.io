---
layout: page
title: 📆 Calendar
description: Google Calendar containing all course events.
nav_order: 3
---

<link rel="stylesheet" href="/assets/office-hours.css?v={{ site.time | date: '%s' }}">
<script id="course-dates" type="application/json">[{% for module in site.modules %}{% unless forloop.first %},{% endunless %}{"week":{{ module.title | slugify | jsonify }},"days":{{ module.days | jsonify }}}{% endfor %}]</script>
<section id="oh" aria-label="Weekly schedule">
  <div class="oh-bar">
    <h1>📆 Calendar</h1>
    <div><button id="prev" aria-label="Previous week">‹</button> <button id="next" aria-label="Next week">›</button></div>
    <strong id="range" aria-live="polite"></strong>
    <small>Ann Arbor time (ET)</small>
  </div>
  <div id="filters" aria-label="Filter events"></div>
  <div id="days"></div>

  <div class="oh-bar oh-foot"><span id="checked"></span><span id="booking-note" hidden></span><button id="refresh">↻ Refresh</button></div>
</section>
<dialog id="oh-portal" aria-labelledby="portal-title">
  <form method="dialog"><button aria-label="Close booking portal">✕</button></form>
  <strong id="portal-title">Suraj’s Office Hours · Zoom</strong>
  <div id="portal-time"></div>
  <p>Select this time on Google Calendar to confirm your appointment.</p>
  <a href="https://calendar.app.google/dnYT3aAczHhPdeuVA" target="_blank" rel="noopener">Book on Google Calendar ↗</a>
</dialog>


[Book a 15-minute Zoom appointment ↗](https://calendar.app.google/dnYT3aAczHhPdeuVA){:target="_blank" rel="noopener"} • <a href="https://calendar.google.com/calendar/embed?height=800&wkst=1&ctz=America%2FDetroit&showPrint=0&showTitle=0&mode=WEEK&showCalendars=0&showTabs=0&src=Y19hMGZiMmVmOGJhY2E4ZTA0ZjVmZTcxMjc3ZWQyYmZkNWUyMjAwZmViYzMwNzhkMjQzMzQ4NmNjYWE5NDdiYjQ0QGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20&src=Y180MTk3M2Y4Yjk1MTU5NDMyM2Y2Mzk5NTNmZTJiNzhhYjkwODlkZWVmNzEyNzMwMmU3NTgzNzBhNmE0ZjRkNmM3QGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20&src=Y18zOTAyZDJkNzI4OGM0MDA4MjMyNDdlZGM4MWRlMWEzM2E0ZDE3NGIyNTM3ZTQyYTYzY2YxOTQ3NzRlZGVmNGFkQGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20&src=Y183MmFiY2MxZjJjNWUyMDJiNTdjMmY4OWY5ODExN2RiMmJhMWVlY2EwOGQ5OWM4MWRmMjA4MjllZjk5N2EzOTBlQGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20&src=Y183NmRlZWI0OGNiYjJmYWMwNTJhNzgwNjI0Y2UyMmEwNDBlNzk2ZDMwNTAzODA2ZmI5NGFmNzhmZDczMzZhNGFjQGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20&color=%23c0ca33&color=%23009688&color=%23d50000&color=%23039be5&color=%23f4511e" target="_blank" rel="noopener">Course Google Calendar ↗</a>

If you can't find us during office hours, post on Ed!
