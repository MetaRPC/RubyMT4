# Translating documentation

## Current translation coverage

The documentation home page and `All_Guides/SDK_Ecosystem` have translations in Spanish (`es`),
Japanese (`ja`) and Brazilian Portuguese (`pt-BR`). The copier guide covers session IDs,
volume steps and demo checks. The integration listing is linked in English.
Other pages currently use the clearly labelled English fallback. Do not describe
the whole SDK reference as translated. The Portuguese website uses `lang=pt`;
the documentation locale is `pt-BR`.

Review the three translations whenever the corresponding English page changes. Preserve SDK identifiers, authentication details and preview
limitations. Full builds must retain reciprocal language links and individual
canonicals for these translations, while untranslated references keep the
English canonical.


## Search indexing and English fallback

Configured locales are translation targets, not a claim that the documentation
has already been translated. An English fallback page remains available at its
existing locale URL, with an English notice and a canonical link to its English
original. The article declares the language of its source content, independently
of the navigation language. The language switcher and HTML/sitemap alternate
links list only translations that exist for that page. Fallback duplicates are
omitted from the sitemap; no documentation URL is deleted or blocked in robots.txt.

Adding a real `page.<locale>.md` translation automatically gives that page its own
canonical URL and includes it in the reciprocal language links and sitemap. Do
not add empty or English-copy files just to enable a language entry. Translate
and review the content first.

`hooks/docs_locales.py` and the sitemap template use the source locale exposed by
mkdocs-static-i18n 1.3.1. Run `python scripts/test_docs_locales.py` and
`python -m mkdocs build` when changing the plugin or templates. The fixture checks
real Spanish/Arabic translations, English fallback, article direction, reciprocal
absolute alternate links and the plain/gzipped sitemap. CI builds a preview
artifact without deploying GitHub Pages from this branch.
