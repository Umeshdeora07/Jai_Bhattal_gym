# Jai Bhattal — Website

The website for **Jai Bhattal, Online Fitness & Nutrition Coach**: a fast, single-page site with plans, results, certificates, FAQ and an enquiry form that sends straight to WhatsApp.

- No database and no monthly fees: enquiries go to Jai's WhatsApp as a ready-made message.
- Plain HTML, CSS and JavaScript, so it works on any free static host (Netlify, GitHub Pages, Cloudflare Pages).

## Folder layout

| Path | What it is |
| --- | --- |
| `docs/index.html` | The whole page: all text and sections |
| `docs/assets/css/styles.css` | Theme: colours, fonts, layout |
| `docs/assets/js/main.js` | WhatsApp links, mobile menu, certificate viewer, form, calorie calculator |
| `docs/assets/js/motion.js`, `docs/assets/css/motion.css` | Animations: intro screen, smooth scrolling, scroll effects (homepage only) |
| `docs/assets/vendor/` | Animation libraries: GSAP 3.15.1 (ScrollTrigger, SplitText) and Lenis 1.3.30 |
| `docs/blog/` | Blog list page and article pages (generated, see below) |
| `docs/assets/img/blog/` | Blog header photos |
| `tools/build_blog.py` | Builds the blog pages |
| `docs/assets/video/` | Jai's intro video, client video stories (compressed), subtitles and cover images |
| `docs/assets/downloads/` | Free 7-day meal plan PDF and coaching plans PDF |
| `docs/assets/img/certificates/` | Certificate images shown on the site |
| `docs/assets/img/photos/` | Stock photos (hero and method cards) |
| `docs/assets/img/og-image.jpg` | Preview image when the link is shared on WhatsApp or social media |
| `docs/CNAME`, `docs/robots.txt`, `docs/sitemap.xml` | The web address for GitHub Pages, and the files that help Google find every page (`sitemap.xml` is written by `tools/build_blog.py`) |
| `instagram-screenshots/`, `photo_*.jpg`, `*.pdf` | Source material (not part of the site) |

## Preview on your computer

Open `docs/index.html` in a browser, or run a small local server from the `docs` folder:

```bash
python3 -m http.server 8000
```

Then visit http://localhost:8000.

## Publish (free)

**Option A: Netlify (recommended; works with a private repository)**

1. Sign up at netlify.com with GitHub.
2. "Add new site" → "Import an existing project" → choose this repository.
3. Netlify reads `netlify.toml` and publishes the `docs` folder. No build step is needed.
4. You get a test address such as `jaibhattal.netlify.app`. Every push to the chosen branch updates the site automatically.

**Option B: GitHub Pages (free only while the repository is public)**

Repository → Settings → Pages → "Deploy from a branch" → choose the branch and the `/docs` folder.

## Connect jaibhattal.com

**Status: live since 4 Dec 2026.** https://www.jaibhattal.com is served by GitHub Pages from the branch `claude/charming-rubin-yiagbr`, folder `/docs`, with a free Let's Encrypt HTTPS certificate. `jaibhattal.com` redirects to `www`. The domain is registered at **GoDaddy**, and its DNS is set as in the table below. Anything pushed to that branch goes live within a minute or two.

The site is already set up for this address: `docs/CNAME` holds `www.jaibhattal.com`, and the link previews, Google settings (`canonical`), `robots.txt` and `sitemap.xml` all use `https://www.jaibhattal.com`.

**With GitHub Pages (no new account needed)**

1. Repository → Settings → Pages → "Deploy from a branch" → choose the branch with the website and the `/docs` folder → Save.
2. On the same page, type `www.jaibhattal.com` under "Custom domain" → Save.
3. In GoDaddy: My Products → jaibhattal.com → **DNS**.
   - Under **Forwarding**, delete any domain forwarding.
   - Under **DNS Records**, delete the `A` record(s) for `@` (they show `Parked` or `13.248.243.5` / `76.223.105.230`).
   - Edit the `CNAME` record for `www`: change its value from `@` to `umeshdeora07.github.io`.
   - Add the four `A` records below. Leave `NS`, `SOA`, `_domainconnect` and any `MX` (email) records as they are.

| Type | Name | Value | TTL |
| --- | --- | --- | --- |
| A | `@` | `185.199.108.153` | 1 hour |
| A | `@` | `185.199.109.153` | 1 hour |
| A | `@` | `185.199.110.153` | 1 hour |
| A | `@` | `185.199.111.153` | 1 hour |
| CNAME | `www` | `umeshdeora07.github.io` | 1 hour |

4. Back in GitHub Pages, wait until the domain check shows as passed, then tick **Enforce HTTPS**. DNS changes usually show within an hour, and can take up to 48 hours. `jaibhattal.com` then forwards to `www.jaibhattal.com` automatically.
5. Optional, recommended: verify the domain in your GitHub account (Settings → Pages → "Add a domain") so no other GitHub account can use it.

**With Netlify**

1. In Netlify: Site settings → Domain management → Add `www.jaibhattal.com`. Netlify shows the DNS records to add.
2. In GoDaddy's DNS page, delete the parked `A` records and any forwarding, and add the records Netlify shows. Keep any MX (email) records.
3. HTTPS switches on automatically. DNS changes can take from a few minutes up to 48 hours.

**After it is live:** add the site in Google Search Console (search.google.com/search-console) and submit `https://www.jaibhattal.com/sitemap.xml` so Google finds every page.

If the address ever changes, update `SITE` in `tools/build_blog.py` and rerun it, then change the same address in `docs/index.html` (`og:url`, `og:image`, `canonical`, and `url` and `image` in the JSON-LD), `docs/robots.txt` and `docs/CNAME`.

## Animations

The homepage has an animation layer on top of the normal site (`docs/assets/js/motion.js` and `docs/assets/css/motion.css`):

1. **Intro screen:** "Jai Bhattal" rises in and the screen lifts away (about 2.5 seconds). Shown once per visit, not on every page load.
2. **Hero:** the headline slides up word by word and the sample-day card swings in; the hero shrinks slightly as you scroll past it.
3. **Statement line:** "Real food from your own kitchen…" darkens word by word as you scroll.
4. **Method photos** wipe open from the bottom.
5. **How it works** (laptops): the section holds still while steps 1 to 4 light up in order. On phones the steps simply rise in.
6. **Numbers count up:** client results (−25 kg, −14 kg) and the About timeline (5,000+).
7. **Cursor and buttons** (mouse only): a circle follows the mouse and shows "Play" on videos and "View" on certificates; buttons pull slightly toward the mouse.
8. **Moving text band** after Results, which speeds up when you scroll fast.
9. **Smooth scrolling,** a header that hides on the way down and returns on the way up, and Jai's video floating against the About text.

Good to know:

- People whose phone or computer is set to **reduce motion** see the normal, still site.
- If the animation files fail to load, the site still works; the intro screen and hero have a safety timer so nothing stays hidden.
- **To switch all animations off,** delete the five `<script>` lines after `main.js` at the bottom of `docs/index.html` and the `motion.css` line in its `<head>` (the statement line and the band stay, as still text).
- Libraries: GSAP is free to use under its [standard licence](https://gsap.com/standard-license), including on commercial sites; Lenis is MIT-licensed.
- The blog pages do not use the animations.

## Calorie & protein calculator

The "Free tool" section works out daily calories, protein, BMI and a healthy weight range, then sends the results to Jai on WhatsApp. Nothing is stored.

| Number | Method |
| --- | --- |
| Calories | Mifflin-St Jeor equation × activity level; fat loss = 80% of maintenance (never below 1,200 kcal for women or 1,500 for men, and never above maintenance); muscle gain = 110% |
| BMI categories | Indian consensus cut-offs (Misra et al., 2009): healthy 18.5–22.9, overweight 23–24.9, obese 25+ |
| Protein | International Society of Sports Nutrition range, 1.4–2.0 g per kg; uses a healthy reference weight (BMI 25) for people above it |
| Food list | Approximate protein per serving of common Indian foods, with a separate list for each food preference: vegetarian, eggetarian, non-veg and vegan (plant foods only) |

The percentages, protein ranges and food list are at the top of the calculator code in `docs/assets/js/main.js` (`GOALS` and `FOODS`).

## Blog

The blog lives in `docs/blog/`. The pages are built by `tools/build_blog.py`, which copies the menu, footer and icons from `docs/index.html`, so the blog always matches the homepage.

- **Add or edit an article:** edit the `POSTS` list in `tools/build_blog.py`, put a 1600×1000 header photo at `docs/assets/img/blog/<slug>.jpg`, then run `python3 tools/build_blog.py`. It also rewrites `docs/sitemap.xml`, so new articles reach Google.
- **After changing the homepage menu or footer:** run the script again so the blog pages pick up the change.
- The four starter articles were drafted from published research (sources are listed at the end of each). Jai should read and approve them before going live.

## Jai's intro video (About section)

The About section opens with Jai's 1-minute intro video (`jai-intro.mp4`, about 3 MB, from the original 15 MB file) and its cover image `posters/jai-intro.jpg`. The About text follows what Jai says in the video: the 2015 doctor's doubt, his certifications, client wins, 5,000+ people and his vision ("no shortcuts, no medicines, more pain-free years").

The video is in Hindi, so it plays with **English subtitles** from `docs/assets/video/jai-intro.en.vtt`. Visitors can switch them off with the CC button in the player. To fix a word, edit the text in that file; the time codes say when each line shows.

## Client video stories

Three client videos play in the Results section ("In their own words"). They are compressed for the web (H.264/AAC, about 2–6 MB each) and only download when a visitor taps play.

| File | Source video | Notes |
| --- | --- | --- |
| `client-story-home-food.mp4` | WhatsApp video, 30 Nov 2026, 11:31:59 | Full video |
| `client-story-14kg.mp4` | `5j.mp4` | Full video |
| `client-story-physique.mp4` | `6.mp4` | Trimmed at 28.4 s to remove the YouTube "Subscribe" ending |

Not used: `7.mp4` (Jai's exercise demo, not a review), `8.mp4` (hard to follow without sound), the 11:30:53 WhatsApp video (shows a photo of Jai) and `4.mp4` (claims about blood sugar and medicines, which are medical claims).

To add or replace a video: compress it with
`ffmpeg -i input.mp4 -vf "scale=540:960,format=yuv420p" -c:v libx264 -preset slow -crf 28 -profile:v main -c:a aac -b:a 96k -movflags +faststart docs/assets/video/<name>.mp4`,
save a cover image in `docs/assets/video/posters/`, and copy one `<figure class="story">` block in the Results section of `docs/index.html`.

## Photo credits

Free stock photos from Pexels, free for commercial use with no attribution required ([Pexels licence](https://www.pexels.com/license/)).

| File | Source |
| --- | --- |
| `hero-food.jpg` | [Meal in pot with bowls of spices and salad](https://www.pexels.com/photo/meal-in-pot-with-bowls-of-spices-and-salad-around-20408435/) |
| `home-cooking.jpg` | [A woman cooking Indian food](https://www.pexels.com/photo/a-woman-cooking-indian-food-3531700/) |
| `paneer-curry.jpg` | [Food in a ceramic bowl on a wooden board](https://www.pexels.com/photo/food-in-a-ceramic-bowl-on-a-wooden-board-12737805/) |
| `dumbbells.jpg` | [Two dumbbells on a black yoga mat](https://www.pexels.com/photo/close-up-photo-of-two-dumbbells-on-black-yoga-mat-8032748/) |
| `blog/protein-from-home-food.jpg` | Same Pexels photo as `paneer-curry.jpg`, larger crop |
| `blog/do-you-need-whey-protein.jpg` | Same Pexels photo as `home-cooking.jpg`, larger crop |
| `blog/does-gym-stop-height.jpg` | Same Pexels photo as `dumbbells.jpg`, larger crop |
| `blog/muscle-loss-after-30.jpg` | [A dumbbell bar loaded with weight plates](https://www.pexels.com/photo/a-dumbbell-bar-loaded-with-weight-plates-on-the-floor-at-the-gym-bodybuilding-equipment-on-a-clean-background-with-empty-space-for-text-fitness-weight-training-or-healthy-lifestyle-conc-17092539/) |

## Common edits

| To change | Where |
| --- | --- |
| WhatsApp number | `WHATSAPP_NUMBER` at the top of `docs/assets/js/main.js` |
| Email for the consultation form | `EMAIL` at the top of `docs/assets/js/main.js` (currently jai.bhattal.fitness@gmail.com) |
| Phone and email shown on the page | "CONTACT / FORM" and "FOOTER" sections of `docs/index.html` |
| Prices or plan features | "PLANS" section of `docs/index.html`, and the `makesOffer` prices near the top |
| Free meal plan or plans PDF | Replace the file in `docs/assets/downloads/` (keep the same file name) |
| Certificates | Add the image to `docs/assets/img/certificates/` and copy one `<button class="cert">` block in the "CERTIFICATES" section |

## Confirm before going live

These are written from the plans PDF, certificates and Instagram profile. Please check them with Jai:

- [ ] **WhatsApp number:** the site uses +91 90342 80004 from the plans PDF.
- [ ] **Plan wording:** the plans now use Jai's own coaching-plans PDF (Dec 2026). Promises such as "feel the difference within 10 days" and the diabetes, fatty liver and ACL rehab support should stay worded as support alongside a doctor or physio, not as guaranteed outcomes.
- [ ] **Credentials:** the site shows only certificates that were uploaded. Jai's PDFs also list ACE-FNS, NASM-CPT and AHA CPR & AED; upload those certificates (and the renewed ACE-CPT) so the site can show them.
- [ ] **Sample day (hero):** the meals are an illustration of a home-food plan; Jai should approve them.
- [ ] **About section and intro video:** check the story wording and the "5,000+ people" figure with Jai. In the video Jai also mentions NASM and a client whose sugar of 450 became normal; the website text leaves those out (no NASM certificate uploaded yet, and the sugar line is a medical claim), but the video and its subtitles still say them.
- [ ] **Photos:** add transformation photos, only with each client's permission.
- [ ] **Client videos:** confirm each client is happy for their video to be on the website.
- [ ] **Testimonials:** add real client reviews when available.
- [ ] **Blog articles:** Jai should read the four starter articles and the myth/fact cards and approve the wording.
