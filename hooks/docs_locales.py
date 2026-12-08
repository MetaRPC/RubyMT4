"""Keep English fallback URLs usable without advertising them as translations."""

from html import escape
import re
from urllib.parse import urljoin


def on_page_context(context, page, config, nav):
    source_locale = context.get("i18n_file_locale")
    requested_locale = context.get("i18n_page_locale")
    if not source_locale or not requested_locale:
        return context

    # i18n exposes fallback files in alternates too. Only actual source-language
    # matches are translations of this page, including its original language.
    actual = {
        locale for locale, file in page.file.alternates.items()
        if file.locale == locale
    }
    config.extra.alternate = [
        {**alt, "link": urljoin(config.site_url, page.file.alternates[alt["lang"]].url)}
        for alt in config.extra.alternate if alt["lang"] in actual
    ]
    context["docs_content_locale"] = source_locale
    context["docs_fallback"] = source_locale != requested_locale
    if context["docs_fallback"]:
        original = page.file.alternates.get(source_locale)
        if original is None:
            raise ValueError(f"Missing canonical source for fallback: {page.file.src_uri}")
        page.canonical_url = urljoin(config.site_url, original.url)
    return context


def on_post_page(output, page, config):
    # The navigation can remain localized; the article's language and direction
    # must describe the actual content, not the language of the requested URL.
    locale = getattr(page.file, "locale", None)
    if not locale:
        return output
    direction = "rtl" if locale.split("-")[0] in {"ar", "fa", "he", "ur"} else "ltr"
    return re.sub(
        r'<article(?=\s|>)',
        f'<article lang="{escape(locale, quote=True)}" dir="{direction}"',
        output, count=1,
    )
