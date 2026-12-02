# ReAlto Partners website: how to make changes

This folder is the live website at https://realtopartners.com. It is plain HTML, CSS and a little
JavaScript, with no build step. What is in this folder on `master` is what is on the server.

## How changes go live

1. Work on a new branch, never directly on `master`.
2. Make the change, then run the site check from the repository root:
   `python3 .github/scripts/check_realto_site.py`
3. Commit, push the branch and open a pull request into `master`. Describe the change in plain words.
4. When the pull request is merged, GitHub Actions ("Deploy ReAlto Partners site") checks the site
   and uploads the changed files to GoDaddy within a couple of minutes. If the check fails, nothing
   is uploaded and the live site stays as it was.

Never put passwords, FTP details or API keys in any file. The FTP login lives only in the repository's
GitHub Secrets.

## Editing rules

- **Shared parts are repeated on every page.** The header, navigation, footer and the Team Bios menu
  appear in all 10 `.html` files. A change to one of them must be made in every file.
- **Pages:** `index.html`, `dan-gomer.html`, `allison-gomer.html`, `dianne-schell.html`,
  `join-exp-realty-team.html` (Why ReAlto), `why-exp-realty.html`, `faq.html`, `podcast.html`,
  `contact.html`, `404.html`.
- **Styles** are in `assets/css/styles.css` (brand colors are variables at the top).
  **Behavior and settings** (form email, social links) are in `assets/js/main.js`, in `SITE` at the top.
- **Images** go in `images/`. For a large photo, also save `-480.jpg` and `-960.jpg` versions so phones
  load the small file, and give every `<img>` a `width`, `height` and a meaningful `alt` (empty `alt=""`
  only for decorative images).
- **Security policy:** `.htaccess` sends a Content Security Policy. Do not add inline `<script>` blocks
  or `onclick=` attributes, and do not load scripts, fonts, frames or images from a new outside site,
  without also updating the policy in `.htaccess`; otherwise the browser blocks them. The existing
  inline scripts are allowed by their sha256 hash, so editing one means updating its hash too.
  Leave the redirect, blocking and caching rules in `.htaccess` as they are unless asked.
- **SEO:** each page has one `<h1>`, a unique `<title>` and meta description, a canonical URL and
  structured data (JSON-LD). When a page's content changes, update its `<lastmod>` date in `sitemap.xml`.
  FAQ structured data (FAQPage) lives only on `faq.html`.
- **Head and face animations are switched off** at the client's request. Do not turn them back on.

## Facts to keep consistent

- Dan and Allison Gomer are the co-founders of ReAlto Partners; Dianne Schell is co-leader.
- ReAlto Partners is a group within eXp Realty. eXp Realty is the brokerage and parent company.
- Based in Denver, with agents in Colorado, Texas, California, Wisconsin and Minnesota, and open to
  agents anywhere.
- Write "ReAlto" with a capital A. Keep the writing warm, plain and human.
- Website forms send to danielgomer1@gmail.com through FormSubmit (`formEndpoint` in `assets/js/main.js`).

More detail (photo sources, hosting, DNS and email records, open items) is in `README.md`.
