---
layout: page
title: 👩‍🏫 Staff
description: A listing of the EECS 245 course staff.
nav_order: 6
---

# {{ page.title }}

Staff coming soon!

{% comment %}

# 👩‍🏫 Staff

{% assign course_staff = site.staffers | sort: "staff_order" %}
{% for staffer in course_staff %}
{% if staffer.role == "IA" or staffer.role == "Grader" %}
{{ staffer }}
{% endif %}
{% endfor %}

{% endcomment %}
