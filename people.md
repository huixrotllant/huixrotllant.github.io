---
layout: default
title: People
---

<style>
.alumni-table { width: 100%; border-collapse: collapse; margin: 0 0 1.5rem; }
.alumni-table td {
  padding: 0.55rem 1rem 0.55rem 0;
  border-top: 1px solid var(--rule, #e3e7eb);
  vertical-align: baseline;
  text-align: left;
  -webkit-hyphens: manual; hyphens: manual;
}
.alumni-table tr:first-child td { border-top: 0; }
.alumni-table .who { width: 34%; color: var(--ink, #17212b); font-weight: 600; }
.alumni-table .when { width: 14%; color: var(--muted, #6b7480); font-variant-numeric: tabular-nums; white-space: nowrap; }
.alumni-table .now { color: var(--text, #36414c); }
.alumni-table .role { display: block; font-weight: 400; color: var(--muted, #6b7480); font-size: 0.9rem; }
.main-content h3.alumni-group { margin: 1.75rem 0 0.4rem; font-size: 1rem; color: var(--muted, #6b7480); font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; }
.students-list { columns: 2; column-gap: 2.5rem; padding: 0; list-style: none; margin: 0; }
.students-list li { margin: 0 0 0.35rem; break-inside: avoid; text-align: left; }
.students-list .when { color: var(--muted, #6b7480); }
@media (max-width: 860px) {
  .alumni-table .who, .alumni-table .when { width: auto; }
  .students-list { columns: 1; }
}
</style>

<h2>Current members</h2>

<div class="people-grid">
  {% assign people = site.people | sort: "order" %}
  {% for person in people %}
    <div class="person-card">
      {% if person.photo %}
        <img src="{{ person.photo | relative_url }}" alt="{{ person.name }}">
      {% endif %}

      <div class="person-info">
        <h3>{{ person.name }}</h3>
        {% if person.position %}
          <p class="person-role"><strong>{{ person.position }}</strong></p>
        {% endif %}

        <p class="person-meta">
          {% if person.orcid %}
            <strong>ORCID:</strong> <a href="https://orcid.org/{{ person.orcid }}">{{ person.orcid }}</a><br>
          {% endif %}
          {% if person.project %}
            <strong>Project:</strong> {{ person.project }}<br>
          {% endif %}
          {% if person.email %}
            <strong>Contact:</strong> <a href="mailto:{{ person.email }}">{{ person.email }}</a><br>
          {% endif %}
          {% if person.scholar %}
            <a href="{{ person.scholar }}">Google Scholar</a><br>
          {% endif %}
          {% if person.linkedin %}
            <a href="{{ person.linkedin }}">LinkedIn</a>
          {% endif %}
        </p>
      </div>
    </div>
  {% endfor %}
</div>

{% assign a = site.data.alumni %}

<h2>Visiting researchers</h2>
<table class="alumni-table">
{% for p in a.visitors %}
  <tr><td class="who">{{ p.name }}<span class="role">{{ p.role }}</span></td><td class="when">{{ p.years }}</td><td class="now">{% if p.now %}Now: {% if p.url %}<a href="{{ p.url }}" target="_blank" rel="noopener">{{ p.now }}</a>{% else %}{{ p.now }}{% endif %}{% endif %}</td></tr>
{% endfor %}
</table>

<h2>Alumni</h2>

<h3 class="alumni-group">PhD students</h3>
<table class="alumni-table">
{% for p in a.phd %}
  <tr><td class="who">{{ p.name }}</td><td class="when">{{ p.years }}</td><td class="now">{% if p.now %}Now: {% if p.url %}<a href="{{ p.url }}" target="_blank" rel="noopener">{{ p.now }}</a>{% else %}{{ p.now }}{% endif %}{% endif %}</td></tr>
{% endfor %}
</table>

<h3 class="alumni-group">Postdocs</h3>
<table class="alumni-table">
{% for p in a.postdocs %}
  <tr><td class="who">{{ p.name }}</td><td class="when">{{ p.years }}</td><td class="now">{% if p.now %}Now: {% if p.url %}<a href="{{ p.url }}" target="_blank" rel="noopener">{{ p.now }}</a>{% else %}{{ p.now }}{% endif %}{% endif %}</td></tr>
{% endfor %}
</table>

<h3 class="alumni-group">Master's and Bachelor's interns</h3>
<ul class="students-list">
{% for p in a.students %}
  <li>{{ p.name }} <span class="when">· {{ p.level }}, {{ p.years }}</span></li>
{% endfor %}
</ul>
