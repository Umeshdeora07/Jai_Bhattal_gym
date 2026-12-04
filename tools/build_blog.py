#!/usr/bin/env python3
"""Build the blog pages for the Jai Bhattal website.

Writes docs/blog/index.html and one page per article. The header, footer,
announcement bar and icons are copied from docs/index.html, so the blog
always matches the homepage.

To add an article: add an entry to POSTS below (and its header photo to
docs/assets/img/blog/<slug>.jpg), then run:

    python3 tools/build_blog.py
"""
import html
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BLOG = DOCS / "blog"
SITE = "https://www.jaibhattal.com"  # the live address; used for link previews, Google and the sitemap
PUBLISHED = ("2026-11-30", "30 November 2026")
BYLINE = "Jai Bhattal Coaching"

POSTS = [
    {
        "slug": "protein-from-home-food",
        "category": "Nutrition",
        "title": "How to get enough protein from <em>home food</em>",
        "plain_title": "How to get enough protein from home food",
        "dek": "You don't need a powder to hit your protein target. Here's how much you need, and how to get it from dal, paneer, dahi, eggs and more.",
        "excerpt": "How much protein you really need, and a sample vegetarian day with about 100 g, all from home food.",
        "image_alt": "A bowl of paneer curry",
        "body": """
<p>Most people trying to lose fat or build muscle don't eat enough protein. The good news: you don't need a single scoop of powder to fix that. Everyday Indian food has plenty, if you plan for it.</p>

<h2>How much protein do you need?</h2>
<p>For people who exercise regularly, the International Society of Sports Nutrition recommends <strong>1.4–2.0 g of protein per kg of body weight per day</strong>. For a 70 kg person, that's roughly 100–140 g a day.</p>
<p>It also helps to spread it out. Aim for about <strong>20–40 g of protein per meal</strong>, rather than one big protein dinner.</p>
<p>If you carry extra weight, base your target on a healthy weight for your height, not your current weight. Our <a href="../index.html#calculator">free calorie and protein calculator</a> does this for you.</p>

<h2>Protein in everyday Indian food</h2>
<table>
  <thead><tr><th>Food</th><th>Serving</th><th>Protein</th></tr></thead>
  <tbody>
    <tr><td>Chicken breast, cooked</td><td>100 g</td><td>~31 g</td></tr>
    <tr><td>Paneer</td><td>100 g</td><td>~18 g</td></tr>
    <tr><td>Soya chunks</td><td>30 g dry</td><td>~15 g</td></tr>
    <tr><td>Eggs</td><td>2 whole</td><td>~12 g</td></tr>
    <tr><td>Besan chilla</td><td>40 g besan</td><td>~9 g</td></tr>
    <tr><td>Milk</td><td>1 glass (250 ml)</td><td>~8 g</td></tr>
    <tr><td>Peanuts</td><td>30 g</td><td>~7 g</td></tr>
    <tr><td>Dal, cooked</td><td>1 katori</td><td>~7 g</td></tr>
    <tr><td>Dahi</td><td>1 bowl (200 g)</td><td>~6 g</td></tr>
    <tr><td>Roasted chana</td><td>30 g</td><td>~6 g</td></tr>
  </tbody>
</table>
<p class="table-note">Approximate values. They vary with recipe, brand and portion size.</p>

<h2>A sample vegetarian day with about 100 g of protein</h2>
<ul>
  <li><strong>Breakfast:</strong> 2 besan chillas (about 80 g besan) with a bowl of dahi: about 24 g</li>
  <li><strong>Lunch:</strong> 2 roti, a katori of dal and 100 g of paneer sabzi: about 31 g</li>
  <li><strong>Snack:</strong> 30 g of roasted chana and a glass of milk: about 14 g</li>
  <li><strong>Dinner:</strong> soya chunk curry (30 g dry soya), a katori of dal and a bowl of dahi: about 28 g</li>
</ul>
<p>That's roughly 97 g, from food your family already eats. Eat eggs or chicken? Swap the paneer for 2 eggs (about 12 g) or 100 g of cooked chicken breast (about 31 g).</p>
<p>Want a ready-made week to follow? <a href="../assets/downloads/jai-bhattal-7-day-meal-plan.pdf" target="_blank" rel="noopener">Download Jai's free 7-day meal plan (PDF)</a>, with veg and non-veg options and raw-weight portions.</p>

<h2>Simple ways to eat more protein</h2>
<ul>
  <li><strong>Put a protein on every plate:</strong> dal, paneer, dahi, eggs, chicken, soya or chana.</li>
  <li><strong>Have a bigger portion of dal</strong> and a smaller portion of rice.</li>
  <li><strong>Plan your snacks:</strong> roasted chana, peanuts, sprouts or a glass of milk instead of biscuits.</li>
  <li><strong>Combine foods:</strong> dal with roti or rice gives a fuller mix of amino acids than either on its own.</li>
</ul>
""",
        "takeaways": [
            "If you exercise, aim for 1.4–2.0 g of protein per kg of body weight a day, spread across meals.",
            "Dal, paneer, dahi, soya, eggs and chicken can cover it without supplements.",
            "Plan protein into every meal and snack.",
        ],
        "cta_title": "Want a meal plan built around <em>your</em> kitchen?",
        "cta_text": "Jai builds a personalised home-food diet that hits your protein target, with no supplements.",
        "sources": [
            ("Jäger R, et al. International Society of Sports Nutrition Position Stand: protein and exercise. J Int Soc Sports Nutr. 2017.", "https://pubmed.ncbi.nlm.nih.gov/28642676/"),
            ("Food protein values are rounded estimates based on common food composition data and vary by recipe.", None),
        ],
    },
    {
        "slug": "do-you-need-whey-protein",
        "category": "Myths",
        "title": "Do you need whey protein? And is it <em>bad for your kidneys?</em>",
        "plain_title": "Do you need whey protein? And is it bad for your kidneys?",
        "dek": "Whey isn't magic, and it isn't poison. Here's what the research says, and why Jai's plans use home food instead.",
        "excerpt": "What whey actually is, what the research says about your kidneys, and why you don't need it.",
        "image_alt": "Hands cooking a home-made Indian meal with a tin of spices",
        "body": """
<p>Walk into any gym and someone will tell you to buy whey. Ask at home and someone will warn you that it damages your kidneys. Both ideas miss the point.</p>

<h2>What whey actually is</h2>
<p>Whey is one of the proteins in milk. It's the liquid left over when milk is turned into cheese or paneer, which is then filtered and dried into a powder. Nutritionally, it's simply a concentrated protein food.</p>

<h2>Is it bad for your kidneys?</h2>
<p>For healthy adults, the research says no. A 2018 systematic review and meta-analysis of 28 studies, covering 1,358 people, compared higher-protein diets with normal or lower-protein diets. <strong>Changes in kidney function were no different between the groups.</strong></p>
<p>There is an important exception: if you already have <strong>kidney disease or reduced kidney function</strong>, your protein intake should be set by your doctor.</p>

<h2>So do you need it?</h2>
<p>No. The International Society of Sports Nutrition notes that active people can meet their protein needs through whole foods. Powders are a convenience, not a requirement, and the same position stand advises focusing on whole-food protein sources.</p>
<p>Whole foods also bring things a powder doesn't: fibre, vitamins, minerals, and meals that actually keep you full.</p>

<h2>Why Jai's plans skip supplements</h2>
<p>Every plan is built from home-made food: dal, paneer, dahi, eggs, chicken and soya. It's food you already buy, it fits your family's meals, and it's a habit you can keep for life. When your protein target is planned properly, a powder becomes unnecessary.</p>
<p>See how in <a href="protein-from-home-food.html">How to get enough protein from home food</a>.</p>
""",
        "takeaways": [
            "Whey is a milk protein, not a drug.",
            "In healthy adults, higher-protein diets haven't been shown to harm kidney function.",
            "If you have kidney problems, follow your doctor's advice on protein.",
            "You can meet your protein needs with home food. A powder is optional.",
        ],
        "cta_title": "Get your protein from <em>real food</em>",
        "cta_text": "Jai's plans use 100% home-made food, with zero supplements and zero medicines.",
        "sources": [
            ("Devries MC, et al. Changes in Kidney Function Do Not Differ between Healthy Adults Consuming Higher- Compared with Lower- or Normal-Protein Diets: A Systematic Review and Meta-Analysis. J Nutr. 2018;148(11):1760–1775.", "https://doi.org/10.1093/jn/nxy197"),
            ("Jäger R, et al. International Society of Sports Nutrition Position Stand: protein and exercise. J Int Soc Sports Nutr. 2017.", "https://pubmed.ncbi.nlm.nih.gov/28642676/"),
        ],
    },
    {
        "slug": "does-gym-stop-height",
        "category": "Myths",
        "title": "Gym se height rukti hai? <em>Does strength training stop growth?</em>",
        "plain_title": "Gym se height rukti hai? Does strength training stop growth?",
        "dek": "A myth that keeps many teenagers out of the gym. Here's what children's health experts actually say.",
        "excerpt": "What children's health experts say about teenagers lifting weights, and how to start safely.",
        "image_alt": "A pair of dumbbells on a training mat",
        "body": """
<p>Many parents worry that lifting weights will stop their child from growing taller. It's one of the most common fitness myths in India, and the research on it is clear.</p>

<h2>The short answer: no</h2>
<p>A 2020 clinical report from the <strong>American Academy of Pediatrics</strong> found no evidence that well-designed strength training harms growth or growth plates in children and teens. A 2014 international consensus of sports medicine and children's health experts reached the same conclusion: the evidence does not support fears that strength training damages growth plates or reduces height.</p>

<h2>Where the myth comes from</h2>
<p>Children have growth plates, softer areas of cartilage near the ends of their bones where growth happens. The worry was that heavy weights would injure them. In practice, the real risks come from <strong>poor technique, lifting too much too soon and training without supervision</strong>, not from strength training itself.</p>

<h2>The benefits of strength training for teens</h2>
<p>Done well, strength training builds stronger muscles and bones, improves movement skills and sports performance, and can help reduce sports injuries. It also builds confidence and healthy habits early.</p>

<h2>How to start safely</h2>
<ul>
  <li><strong>Learn technique first</strong>, with bodyweight exercises and light weights.</li>
  <li><strong>Get qualified supervision</strong>, especially at the start.</li>
  <li><strong>Progress slowly:</strong> add weight only when the form is solid.</li>
  <li><strong>Rest and recover:</strong> leave a day between hard sessions, and sleep well.</li>
</ul>

<h2>What actually decides height</h2>
<p>Height is mostly decided by genetics. Good nutrition, enough protein and sleep help a child reach their potential. Staying away from the gym won't make anyone taller.</p>
""",
        "takeaways": [
            "Well-supervised strength training does not stunt growth.",
            "Good technique, supervision and slow progress keep teens safe.",
            "Strength training builds stronger muscles and bones.",
        ],
        "cta_title": "Have a question about <em>your</em> training?",
        "cta_text": "Book a free consultation and Jai will help you train safely for your age and goal.",
        "sources": [
            ("Stricker PR, Faigenbaum AD, McCambridge TM. Resistance Training for Children and Adolescents. Pediatrics. 2020;145(6):e20201011.", "https://doi.org/10.1542/peds.2020-1011"),
            ("Lloyd RS, et al. Position statement on youth resistance training: the 2014 International Consensus. Br J Sports Med. 2014.", "https://pubmed.ncbi.nlm.nih.gov/24055781/"),
            ("American College of Sports Medicine. Mythbusting youth resistance training.", "https://acsm.org/mythbusting-youth-resistance-training/"),
        ],
    },
    {
        "slug": "muscle-loss-after-30",
        "category": "Health",
        "title": "Muscle loss after 30: <em>why strength training matters</em>",
        "plain_title": "Muscle loss after 30: why strength training matters",
        "dek": "Sarcopenia, the slow loss of muscle with age, starts earlier than most people think. The good news: you can slow it down, and even rebuild muscle.",
        "excerpt": "Muscle loss begins in your thirties. Here's how strength training and protein slow it down.",
        "image_alt": "A loaded dumbbell on a gym floor",
        "body": """
<p>Most people think muscle loss is something that happens in old age. In reality, it begins quietly in your thirties.</p>

<h2>What is sarcopenia?</h2>
<p>Sarcopenia is the gradual loss of muscle mass and strength that comes with age. After 30, people lose roughly <strong>3–5% of their muscle mass every decade</strong>, and the loss speeds up later in life if nothing is done about it.</p>

<h2>Why it matters</h2>
<p>Muscle isn't just about looks. It's what lets you climb stairs, carry shopping, get up from the floor and keep your balance. Losing it makes everyday life harder and raises the risk of falls as you get older.</p>

<h2>Early signs to watch for</h2>
<ul>
  <li>A weaker grip, like struggling to open jars</li>
  <li>Getting up from the floor or a low chair feels harder</li>
  <li>Stairs leave you more tired than before</li>
  <li>Your walking pace is slowing down</li>
</ul>

<h2>What slows it down</h2>
<h3>1. Strength training</h3>
<p>Progressive resistance training, gradually lifting heavier over time, is the most effective way to build and keep muscle at any age. The World Health Organization recommends muscle-strengthening activity on <strong>at least 2 days a week</strong> for adults.</p>
<h3>2. Enough protein</h3>
<p>Muscle needs protein to rebuild. Harvard Health suggests about 1–1.2 g per kg of body weight a day for older adults doing strength training, and people who train hard may need more. Home food like dal, paneer, dahi, eggs and chicken can cover it: see <a href="protein-from-home-food.html">our protein guide</a>.</p>
<h3>3. Move every day</h3>
<p>Walking, taking the stairs and staying active between workouts all help protect your strength and mobility.</p>

<h2>It's never too late</h2>
<p>Research shows older adults can still build muscle and strength with resistance training. Strength often improves first, within weeks, and muscle size follows. The best time to start was years ago. The second best time is now.</p>
""",
        "takeaways": [
            "Muscle loss starts around 30, at roughly 3–5% per decade.",
            "Strength training at least twice a week is the best defence.",
            "Eat enough protein from home food to support your muscles.",
            "You can build muscle at any age.",
        ],
        "cta_title": "Start building strength, <em>at any age</em>",
        "cta_text": "Jai creates training and home-food plans that fit your age, routine and goals.",
        "sources": [
            ("Office on Women's Health. About sarcopenia.", "https://womenshealth.gov/sarcopenia/about-sarcopenia"),
            ("Harvard Health Publishing. Preserve your muscle mass.", "https://www.health.harvard.edu/staying-healthy/preserve-your-muscle-mass"),
            ("Harvard Health Publishing. A guide to combatting sarcopenia and preserving muscle mass as you get older.", "https://www.health.harvard.edu/healthy-aging-and-longevity/a-guide-to-combatting-sarcopenia-and-preserving-muscle-mass-as-you-get-older"),
            ("World Health Organization. WHO guidelines on physical activity and sedentary behaviour. 2020.", "https://www.who.int/publications/i/item/9789240015128"),
            ("Scientific American. How to keep muscles strong as you age.", "https://www.scientificamerican.com/article/how-to-keep-muscles-strong-as-you-age/"),
        ],
    },
]


# ---------------------------------------------------------------------------
# Shared parts copied from the homepage
# ---------------------------------------------------------------------------
def between(text, start, end):
    i = text.index(start)
    j = text.index(end, i)
    return text[i:j]


def relink(fragment):
    """Rewrite homepage-relative links for pages inside docs/blog/."""
    fragment = re.sub(r'(<a\b[^>]*?\shref=")#', r"\1../index.html#", fragment)
    fragment = fragment.replace('href="blog/', 'href="')
    fragment = fragment.replace('src="assets/', 'src="../assets/').replace('href="assets/', 'href="../assets/')
    return fragment


home = (DOCS / "index.html").read_text(encoding="utf-8")
ANNOUNCE = relink(between(home, "<!-- ============ ANNOUNCEMENT ============ -->", "<!-- ============ HEADER ============ -->"))
HEADER = relink(between(home, "<!-- ============ HEADER ============ -->", '<main id="main">'))
HEADER = HEADER.replace('<a href="index.html">Blog</a>', '<a href="index.html" class="is-current" aria-current="page">Blog</a>', 1)
FOOTER = relink(between(home, "<!-- ============ FOOTER ============ -->", "<!-- Certificate viewer -->"))
ICONS = between(home, "<!-- ============ ICONS ============ -->", '<script src="assets/js/main.js"')


def page(title, description, image, body, json_ld, path):
    image = SITE + image.replace("..", "", 1)  # link previews need the full address
    url = f"{SITE}/{path}"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <meta name="theme-color" content="#f2f0ea">
  <link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{image}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">
  <link rel="canonical" href="{url}">
  <link rel="stylesheet" href="../assets/css/styles.css">
  <script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>

  {ANNOUNCE.strip()}

  {HEADER.strip()}

  <main id="main">
{body}
  </main>

  {FOOTER.strip()}

  {ICONS.strip()}

  <script src="../assets/js/main.js" defer></script>
</body>
</html>
"""


def read_time(body):
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    return max(2, math.ceil(words / 200))


def card(post, extra_class=""):
    return f"""          <a class="post-card reveal{extra_class}" href="{post['slug']}.html">
            <div class="post-card-img"><img src="../assets/img/blog/{post['slug']}.jpg" alt="{html.escape(post['image_alt'])}" loading="lazy" width="1600" height="1000"></div>
            <p class="post-meta">{post['category']} <span>· {post['minutes']} min read</span></p>
            <h2>{post['plain_title']}</h2>
            <p class="post-excerpt">{post['excerpt']}</p>
            <span class="link-arrow">Read article <span class="arrow" aria-hidden="true">→</span></span>
          </a>"""


def build():
    BLOG.mkdir(exist_ok=True)
    for post in POSTS:
        post["minutes"] = read_time(post["body"])

    # Blog index
    cards = "\n".join(card(p) for p in POSTS)
    index_body = f"""    <section class="blog-hero">
      <div class="container">
        <p class="kicker">Blog</p>
        <h1>Fitness, food &amp; myths, <em>explained.</em></h1>
        <p class="lead">Straight answers on eating, training and staying healthy with Indian home food. No hype, and no supplements to sell.</p>
      </div>
    </section>

    <div class="container">
      <div class="posts">
{cards}
      </div>

      <div class="blog-cta reveal">
        <div>
          <h2>Want a plan built around <em>your</em> food?</h2>
          <p>Get a personalised diet and training plan from Jai.</p>
        </div>
        <a class="btn btn-light" href="../index.html#contact"><span>Book a free consultation</span></a>
      </div>
    </div>"""
    (BLOG / "index.html").write_text(page(
        "Blog | Jai Bhattal, Online Fitness & Nutrition Coach",
        "Straight answers on eating, training and staying healthy with Indian home food: protein, myths and muscle.",
        "../assets/img/og-image.jpg",
        index_body,
        {"@context": "https://schema.org", "@type": "Blog", "name": "Jai Bhattal Blog",
         "url": f"{SITE}/blog/",
         "blogPost": [{"@type": "BlogPosting", "headline": p["plain_title"], "url": f"{SITE}/blog/{p['slug']}.html"} for p in POSTS]},
        "blog/",
    ), encoding="utf-8")

    # Articles
    for post in POSTS:
        others = [p for p in POSTS if p is not post][:3]
        takeaways = "\n".join(f"          <li>{t}</li>" for t in post["takeaways"])
        sources = "\n".join(
            f'          <li>{html.escape(text)} <a href="{url}" target="_blank" rel="noopener">Link</a></li>' if url
            else f"          <li>{html.escape(text)}</li>"
            for text, url in post["sources"])
        more = "\n".join(card(p) for p in others)
        body = f"""    <article class="article">
      <div class="article-wrap">
        <p class="crumbs"><a href="index.html">Blog</a> &nbsp;/&nbsp; {post['category']}</p>
        <h1>{post['title']}</h1>
        <p class="article-dek">{post['dek']}</p>
        <p class="article-meta">{BYLINE} · {PUBLISHED[1]} · {post['minutes']} min read</p>
      </div>
      <figure class="article-hero"><img src="../assets/img/blog/{post['slug']}.jpg" alt="{html.escape(post['image_alt'])}" width="1600" height="1000"></figure>
      <div class="article-wrap article-body">
{post['body'].strip()}

        <div class="takeaways">
          <p class="takeaways-title">Key takeaways</p>
          <ul>
{takeaways}
          </ul>
        </div>

        <div class="article-cta">
          <h2>{post['cta_title']}</h2>
          <p>{post['cta_text']}</p>
          <div class="cta-actions">
            <a class="btn btn-light" href="../index.html#contact"><span>Book a free consultation</span></a>
            <a class="btn btn-line-light" href="../index.html#calculator"><span>Try the calculator</span></a>
          </div>
        </div>

        <div class="sources">
          <p class="sources-title">Sources</p>
          <ol>
{sources}
          </ol>
          <p class="article-note">This article is general information, not medical advice. If you have a medical condition, talk to your doctor before changing your diet or training.</p>
        </div>
      </div>
    </article>

    <section class="section section-alt more-posts">
      <div class="container">
        <header class="section-head">
          <div>
            <p class="kicker">Keep reading</p>
            <h2>More from the <em>blog</em></h2>
          </div>
          <a class="link-arrow" href="index.html">All articles <span class="arrow" aria-hidden="true">→</span></a>
        </header>
        <div class="posts">
{more}
        </div>
      </div>
    </section>"""
        (BLOG / f"{post['slug']}.html").write_text(page(
            f"{post['plain_title']} | Jai Bhattal",
            post["dek"],
            f"../assets/img/blog/{post['slug']}.jpg",
            body,
            {"@context": "https://schema.org", "@type": "BlogPosting", "headline": post["plain_title"],
             "description": post["dek"], "datePublished": PUBLISHED[0],
             "author": {"@type": "Organization", "name": BYLINE},
             "url": f"{SITE}/blog/{post['slug']}.html",
             "image": f"{SITE}/assets/img/blog/{post['slug']}.jpg"},
            f"blog/{post['slug']}.html",
        ), encoding="utf-8")
        print(f"wrote blog/{post['slug']}.html ({post['minutes']} min read)")
    print("wrote blog/index.html")

    # Sitemap for Google: the homepage, the blog index and every article
    pages = [("", "1.0"), ("blog/", "0.8")] + [(f"blog/{p['slug']}.html", "0.7") for p in POSTS]
    urls = "\n".join(
        f"  <url><loc>{SITE}/{path}</loc><lastmod>{PUBLISHED[0]}</lastmod><priority>{prio}</priority></url>"
        for path, prio in pages
    )
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n", encoding="utf-8")
    print("wrote sitemap.xml")


if __name__ == "__main__":
    build()
