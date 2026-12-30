# Sahyora Digital & Construction

Static website for Sahyora Digital & Construction, built with HTML, CSS, and JavaScript. No package manager, build step, or server-side runtime is required.

## Project files

- `index.html` is the website entry point.
- `css/style.css` contains the responsive layout and themes.
- `js/main.js` handles navigation, animations, theme selection, enquiry-list interactions, and WhatsApp links.
- `assets/` contains the site's images, service illustrations, and favicon.
- `_v1/` is an older reference copy. It is retained in the repository but excluded from the deployed site.

## Deploy with GitHub Pages

The workflow in `.github/workflows/deploy.yml` deploys the static site whenever code is pushed to `main`. It can also be started manually from the repository's **Actions** tab. The workflow uploads the website files from the repository root (excluding repository metadata, documentation, and `_v1/`) without running a build command.

To enable deployment:

1. Push this project to a GitHub repository, with the default branch named `main`.
2. In the repository, open **Settings → Pages** and set the build and deployment source to **GitHub Actions**.
3. Open **Actions** and confirm that **Deploy website to GitHub Pages** completes successfully.
4. Visit the Pages URL shown in the workflow's `github-pages` deployment environment. For a project repository, the URL is `https://USERNAME.github.io/REPOSITORY-NAME/`.

The custom domain `sahyoraworks.com` is set in the repository's **Settings → Pages**. All canonical, Open Graph, structured-data, `robots.txt` and `sitemap.xml` URLs use `https://sahyoraworks.com/`. If the domain ever changes, update them all, plus `SITE` in `tools/build_pages.py`.

## Service pages and SEO

The live site is https://sahyoraworks.com/. Each service has its own page under `services/` (for example `services/construction-company-chikkamagaluru/`), with its own title, description, FAQ and structured data. These pages and `sitemap.xml` are generated:

1. Edit the content in `tools/build_pages.py`.
2. Run `python tools/build_pages.py` from the repository root.
3. Commit the changed files under `services/` and `sitemap.xml`.

The homepage (`index.html`) is edited by hand. `tools/` is not deployed.

After each deploy, the workflow sends every URL in `sitemap.xml` to IndexNow, which passes them to Bing and other IndexNow search engines. The key file `61a22f7289317c00a7c427b784f01a02.txt` at the site root proves ownership. Keep it, and keep the key in `.github/workflows/deploy.yml` the same.

## Analytics (Google Analytics 4)

The Measurement ID is `G-H5VX80HPK3`. The Google tag is in the `<head>` of `index.html`, `404.html` and the template in `tools/build_pages.py`. `js/analytics.js` sends the events and also contains the ID. If the ID changes, update all four and rebuild the service pages.

Only visits to sahyoraworks.com are counted. Local previews are ignored.

GA4 reports visitors, sessions, traffic sources, landing pages, engagement time, scroll depth and outbound clicks without extra setup. `js/analytics.js` and `js/main.js` also send these custom events. Each one includes `page_type`, and `service_page` when it happens on a service page:

| Event | When it fires |
| --- | --- |
| `generate_lead` | The contact form or enquiry list is sent on WhatsApp |
| `whatsapp_click` | Any WhatsApp button is clicked (`link_location` names the section) |
| `click_to_call` / `email_click` / `directions_click` / `social_click` | Phone, email, Google Maps, Instagram or LinkedIn links |
| `add_to_enquiry` / `remove_from_enquiry` | A service is added to or removed from the enquiry list |
| `enquiry_form_start` | Someone starts filling in the contact form |
| `service_page_click` | A link to a service page is clicked (`link_service` names the service) |
| `section_view` | A section reaches the middle of the screen (shows where people stop scrolling) |
| `faq_open` / `civil_card_open` / `enquiry_drawer_open` / `form_error` | Smaller interactions |
| `page_not_found` | Someone lands on the 404 page |

No visitor names, phone numbers or messages are sent to Google.

### Settings to make in Google Analytics

These are made at analytics.google.com, under **Admin**, not in the code:

1. **Key events:** mark `generate_lead`, `whatsapp_click` and `click_to_call` as key events. Sending the enquiry list fires both `whatsapp_click` and `generate_lead`, so don't add the two together.
2. **Custom definitions:** create event-scoped custom dimensions for `page_type`, `service_page`, `link_location`, `link_service`, `contact_person`, `method`, `service`, `service_category`, `section_id` and `question`. They only collect data from the day they are created.
3. **Data retention:** set event data to 14 months.
4. **Internal traffic:** define your office IP address under the web stream's tag settings, then activate the filter under **Data filters**.
5. **Product links:** link Search Console, and Google Ads if you run ads.

## Local preview

Open `index.html` directly in a browser or serve the repository root with any static-file server. External Google Fonts and the anime.js CDN require an internet connection.
