# rhyshanscombe.com

Personal portfolio site. Plain HTML and CSS, hosted on GitHub Pages.

- All page content lives in `build_site.py`. Edit it, then run `python3 build_site.py` to rebuild the pages.
- Images, fonts and the CV PDF live in `assets/`.
- `CNAME` points GitHub Pages at rhyshanscombe.com.

## Rebuilding
Run `SITE_EMAIL="<the contact address>" python3 build_site.py`. Without SITE_EMAIL the contact buttons fall back to LinkedIn.
The stylesheet link carries a version number that changes whenever the CSS changes, so browsers never mix old styles with new pages.
