---
layout: default
title: News
---

<style>
/* Each news item can be linked to directly (news.html#<title>) from the home page */
.news-card { scroll-margin-top: 5rem; }
.news-card:target .news-text h3 { color: var(--accent, #1f5c70); }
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
