# Yasmine Muniz-Diaz | Engineering Portfolio

GitHub repository: `SaladLover2000/YM_-engineering-portfolio`

Public site after deployment: <https://saladlover2000.github.io/YM_-engineering-portfolio/>

## Deploy

1. Extract this ZIP. Create or open the GitHub repository named
   `YM_-engineering-portfolio` under the `SaladLover2000` account. For a new
   repository, choose **Public** and leave it empty.
2. Add the extracted files to the repository root, including the hidden
   `.github` directory. The repository root should contain `build.py`,
   `dist/`, and `.github/workflows/deploy-pages.yml`. Use Git or GitHub
   Desktop to preserve the directory structure. If the repository already
   has content, clone it first and commit the files there.
3. In the repository, open **Settings → Pages**. Under **Build and
   deployment**, set **Source** to **GitHub Actions**.
4. Push the files to `main`. In **Actions**, open **Deploy portfolio to
   GitHub Pages** and check that the deploy completes. If the files were
   pushed before Pages was configured, select **Run workflow** on `main`.
5. Open <https://saladlover2000.github.io/YM_-engineering-portfolio/> in a private browser window and
   check the navigation, videos, and résumé and CV downloads.

The workflow publishes the prebuilt `dist/` directory. GitHub Pages serves
`dist/index.html` as the homepage. No application server, package install,
ChatGPT session, or Site account is required.

## Preview or edit locally

From the extracted repository root, run:

```sh
python3 -m http.server 8000 --directory dist
```

Open <http://localhost:8000/>. The site uses relative links for its internal
pages and bundled assets.

`build.py` generates the HTML using Python 3's standard library.
`case-space.json` holds the banner image settings and credits. Source CSS,
browser JavaScript, and media live in `dist/`. After editing the generator
or its inputs, run `python3 build.py` from the repository root, then commit
the source changes and regenerated HTML. The original `.openai/hosting.json`
is included for source completeness and is unused by GitHub Pages.

## Public visibility and external links

This export retains all assets from the current portfolio, including the full
FUNDESTEAM report, local document copies, and videos. A public repository
makes those files accessible even when a page does not link to them. Confirm
that each file is intended for public distribution before pushing.

Résumé and CV buttons open the PDFs bundled with this repository. Visitors
do not need a Google or ChatGPT account.
Third-party reference links also retain their original destinations.
