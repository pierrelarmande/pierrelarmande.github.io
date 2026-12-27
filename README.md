# pierrelarmande.github.io

Personal website, served by GitHub Pages with the
[TeXt](https://github.com/kitian616/jekyll-TeXt-theme) theme (v2.2.6).

Pages are Markdown files; the navigation bar is in `_data/navigation.yml`.

Local preview:

    bundle install
    bundle exec jekyll serve

## Publications

`publications.md` is generated from HAL: do not edit it by hand. A GitHub
Actions workflow runs `scripts/update_publications.py` every Monday (or from
the Actions tab) and opens a pull request when the list changes. References
missing from HAL go in `scripts/manual_publications.json`.

Run the tests with `python3 -m unittest discover -s tests`.
