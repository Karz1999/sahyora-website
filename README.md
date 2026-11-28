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

The workflow does not configure a custom domain. After choosing the repository name and confirming the Pages URL, update the existing canonical, Open Graph, structured-data, `robots.txt`, and `sitemap.xml` URLs in `index.html`, `robots.txt`, and `sitemap.xml` to match that URL. A custom domain can be configured later in GitHub Pages.

## Local preview

Open `index.html` directly in a browser or serve the repository root with any static-file server. External Google Fonts and the anime.js CDN require an internet connection.
