---
layout: default
title: All news
---

<style>
/* Each news item can be linked to directly (news.html#<title>) from the home page */
.news-card { scroll-margin-top: 5rem; transition: background-color 0.4s; }
/* The item opened from the home page: tinted background and a blue bar on the left */
.news-card:target,
.news-card.is-target {
  background: var(--accent-tint, #eef4f6);
  box-shadow: -1rem 0 0 var(--accent-tint, #eef4f6), 1rem 0 0 var(--accent-tint, #eef4f6), inset 4px 0 0 var(--accent, #1f5c70);
  border-radius: 2px;
  padding-left: 1rem;
}
.news-card:target .news-text h3,
.news-card.is-target .news-text h3 { color: var(--accent, #1f5c70); }
.news-text p { margin: 0 0 0.6rem; }
</style>

<section class="news">

{% assign news = site.news | sort: "date" | reverse %}

{% for item in news %}
<div class="news-card" id="{{ item.title | slugify }}">

    {% if item.image %}
    <div class="news-image">
        <img src="{{ item.image | relative_url }}" alt="">
    </div>
    {% endif %}

    <div class="news-text">
        <div class="news-date">{{ item.date | date: "%-d %B %Y" }}</div>
        <h3>{{ item.title }}</h3>
        {{ item.content | markdownify }}
    </div>

</div>
{% endfor %}

</section>

<script>
/* Pictures load after the browser has jumped to the item and push it down:
   jump again once everything has loaded, and mark the item. */
(function () {
  function goToTarget() {
    if (!location.hash) return;
    var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!el) return;
    document.querySelectorAll('.news-card.is-target').forEach(function (c) { c.classList.remove('is-target'); });
    el.classList.add('is-target');
    el.scrollIntoView({ block: 'start' });
  }
  document.addEventListener('DOMContentLoaded', goToTarget);
  window.addEventListener('load', goToTarget);
  window.addEventListener('hashchange', goToTarget);
})();
</script>
