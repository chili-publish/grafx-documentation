import gzip
import os
import re
from datetime import date
from xml.sax.saxutils import escape

from mkdocs.plugins import event_priority

# Remove GraFx Publisher and unlisted landing pages from search. Pages stay
# published; they're just kept out of the local search box, marked noindex for
# Google, and dropped from the sitemap.
#
# "landing/" holds direct-link landing pages: not in the nav, not in search,
# not indexed. Anything dropped in docs/landing/ is covered automatically.
EXCLUDE_PREFIXES = ("GraFx-Publisher/", "landing/")

NOINDEX_META = '<meta name="robots" content="noindex, nofollow">'

# Release posts with an `email_summary` front-matter field get a
# <chili:emailSummary> element in their RSS feed items. The email tool that
# watches the feed sends an email for each item that carries one.
RSS_FEEDS = ("feed_rss_created.xml", "feed_rss_updated.xml")
CHILI_RSS_NS = "https://docs.chiligrafx.com/rss"

# Page canonical URL -> email summary, collected while pages build.
_email_summaries = {}


def on_pre_build(config, **kwargs):
    """Reset collected email summaries so `mkdocs serve` rebuilds start clean."""
    _email_summaries.clear()


def on_page_markdown(markdown, page, config, files, **kwargs):
    """Remove EXCLUDE_PREFIXES pages from the local search index, and collect
    `email_summary` front matter for the RSS feeds.

    Search exclusion is applied by path, so new pages under those folders are
    covered without editing each file's front matter. Runs before the search
    index is built.
    """
    if page.file.src_uri.startswith(EXCLUDE_PREFIXES):
        page.meta.setdefault("search", {})["exclude"] = True
    summary = page.meta.get("email_summary")
    if summary and page.canonical_url:
        _email_summaries[page.canonical_url] = " ".join(str(summary).split())
    return markdown


@event_priority(-101)
def on_page_context(context, page, config, **kwargs):
    """Make images zoom on the release notes overview pages.

    The blog plugin renders the posts on its overview, archive and category
    pages itself, so the glightbox plugin never sees them. It adds the posts to
    the context at priority -100, so this has to run after it.
    """
    glightbox = config.plugins.get("glightbox")
    if glightbox:
        for post in context.get("posts") or []:
            post.content = glightbox.on_page_content(post.content, page, config)
    return context


def on_post_page(output, page, config, **kwargs):
    """Add a noindex robots meta to EXCLUDE_PREFIXES pages for Google.

    Pages stay crawlable (no robots.txt block) so Googlebot can read the tag.
    """
    if page.file.src_uri.startswith(EXCLUDE_PREFIXES) and "</head>" in output:
        return output.replace("</head>", f"{NOINDEX_META}\n</head>", 1)
    return output


def on_post_build(config, **kwargs):
    """Post-build fixes for llms.txt/llms-full.txt and the sitemap.

    1. Rewrites /index.md URLs to trailing-slash URLs, since the static site
       does not serve .md files (the mkdocs-llmstxt plugin uses source paths).
    2. Injects a 'Last updated' date into llms-full.txt so AI assistants can
       assess content freshness when the file is cached or mirrored.
    3. Drops EXCLUDE_PREFIXES URLs from sitemap.xml so Google isn't pointed at
       the noindex'd pages.
    4. Removes the GraFx Publisher pointer/links from the llms.txt files.
    5. Adds <chili:emailSummary> to RSS items whose post has `email_summary`.
       Runs after the rss plugin has written the feeds (hooks run after
       plugins).
    """
    site_dir = config["site_dir"]
    today = date.today().isoformat()

    for filename in ("llms.txt", "llms-full.txt"):
        filepath = os.path.join(site_dir, filename)
        if not os.path.exists(filepath):
            continue
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        content = content.replace("/index.md", "/")
        if filename == "llms-full.txt":
            # Insert after the H1 title line (first line starting with "# ")
            lines = content.splitlines(keepends=True)
            for i, line in enumerate(lines):
                if line.startswith("# "):
                    lines.insert(i + 1, f"\n> Last updated: {today}\n")
                    break
            content = "".join(lines)
        content = _strip_llms(content, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

    _strip_sitemap(site_dir)
    _add_email_summaries(site_dir)


def _add_email_summaries(site_dir):
    """Add <chili:emailSummary> to RSS items whose post has `email_summary`.

    Items without an `email_summary` are left untouched (no element at all).
    The chili namespace is declared on <rss> in every feed.
    """
    for name in RSS_FEEDS:
        path = os.path.join(site_dir, name)
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8") as f:
            xml = f.read()

        def add(match):
            item = match.group(0)
            link = re.search(r"<link>([^<]*)</link>", item)
            summary = link and _email_summaries.get(link.group(1).strip())
            if not summary:
                return item
            element = f"<chili:emailSummary>{escape(summary)}</chili:emailSummary>"
            return item.replace("</item>", f"{element} </item>", 1)

        xml = re.sub(r"<item>.*?</item>", add, xml, flags=re.DOTALL)
        if "xmlns:chili=" not in xml:
            xml = xml.replace("<rss ", f'<rss xmlns:chili="{CHILI_RSS_NS}" ', 1)
        with open(path, "w", encoding="utf-8") as f:
            f.write(xml)


def _strip_sitemap(site_dir):
    """Drop EXCLUDE_PREFIXES URLs from sitemap.xml and refresh sitemap.xml.gz."""
    path = os.path.join(site_dir, "sitemap.xml")
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        xml = f.read()
    segments = tuple(f"/{prefix}" for prefix in EXCLUDE_PREFIXES)

    def keep(match):
        block = match.group(0)
        loc = re.search(r"<loc>([^<]*)</loc>", block)
        if loc and any(seg in loc.group(1) for seg in segments):
            return ""
        return block

    xml = re.sub(r"\s*<url>.*?</url>", keep, xml, flags=re.DOTALL)
    with open(path, "w", encoding="utf-8") as f:
        f.write(xml)
    with open(path, "rb") as f_in, gzip.open(path + ".gz", "wb") as f_out:
        f_out.writelines(f_in)


def _strip_llms(content, filename):
    """Remove GraFx Publisher references from an llms.txt file's content."""
    result = content
    # Drop the "## GraFx Publisher" section (heading through the next heading or
    # page separator) from the full dump.
    if filename == "llms-full.txt":
        result = re.sub(
            r"^## GraFx Publisher\n.*?(?=^#|^_{3,})",
            "",
            result,
            flags=re.DOTALL | re.MULTILINE,
        )
    # Drop any remaining line that links into an excluded folder.
    segments = tuple(f"/{prefix}" for prefix in EXCLUDE_PREFIXES)
    kept = [
        line
        for line in result.splitlines(keepends=True)
        if not ("](" in line and any(seg in line for seg in segments))
    ]
    return "".join(kept)
