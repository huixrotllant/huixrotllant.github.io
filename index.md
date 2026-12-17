---
layout: default
title: Huix-Rotllant Research Group
---

<style>
/* Compact news list for the home page: date + headline, one line each */
.news-compact { list-style: none; margin: 0; padding: 0; }
.news-compact li {
  display: flex;
  gap: 1.5rem;
  align-items: baseline;
  margin: 0;
  padding: 0.6rem 0;
  border-top: 1px solid var(--rule, #e3e7eb);
  text-align: left;
}
.news-compact li:first-child { border-top: 0; padding-top: 0; }
.news-compact .date {
  flex: 0 0 8.5rem;
  color: var(--muted, #6b7480);
  font-size: 0.9rem;
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
}
.news-compact .headline { color: var(--ink, #17212b); }
.news-compact .headline:hover { color: var(--accent, #1f5c70); text-decoration: underline; text-underline-offset: 2px; }
.news-more { margin-top: 1rem; font-size: 0.95rem; font-weight: 600; }
@media (max-width: 860px) {
  .news-compact li { flex-direction: column; gap: 0.1rem; }
  .news-compact .date { flex: none; }
}
</style>

<section class="intro">

<h2>Computational Photochemistry and Excited-State Dynamics</h2>

<div class="research-banner">
We develop theoretical and computational methods to investigate the photochemistry of molecular systems in complex environments. Our research combines electronic-structure theory, nonadiabatic dynamics, spectroscopy, and multiscale QM/MM approaches to understand how molecules absorb light, transfer energy, and undergo chemical transformations.
</div>

</section>

<section class="news">

<h2>Latest news</h2>

{% assign news = site.news | sort: "date" | reverse %}
{% assign shown = 0 %}
<ul class="news-compact">
{% for item in news %}{% if item.home != false and shown < 5 %}{% assign shown = shown | plus: 1 %}
  <li><span class="date">{{ item.date | date: "%-d %b %Y" }}</span><a class="headline" href="{{ '/news.html' | relative_url }}#{{ item.title | slugify }}">{{ item.title }}</a></li>
{% endif %}{% endfor %}
</ul>

<p class="news-more"><a href="{{ '/news.html' | relative_url }}">All news →</a></p>

</section>
