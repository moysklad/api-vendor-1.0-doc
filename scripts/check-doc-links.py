#!/usr/bin/env python3
"""Check links in the built site or external links in React Markdown."""

from __future__ import annotations

import argparse
import re
import sys
import time
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urljoin, urlparse, urlsplit, urlunsplit
from urllib.request import Request, urlopen


SITE_ORIGIN = "http://docs.local"
LOCAL_HOSTS = {"docs.local", "localhost", "127.0.0.1", "::1"}
DEFAULT_EXTERNAL_ALLOWLIST = Path(__file__).with_name("check-doc-links-allowlist.txt")
IGNORED_SCHEMES = {"mailto", "tel", "javascript", "data"}
IGNORED_EXTERNAL_PREFIXES = (
    ("api.moysklad.ru", "/api/remap/1.2"),
    ("apps-api.moysklad.ru", "/api/vendor/1.0"),
)
REQUEST_HEADERS = {
    "User-Agent": "doc-link-checker/1.0",
    "Accept": "*/*",
    "Accept-Encoding": "gzip",
}
REQUEST_ATTEMPTS = 2

LINK_RE = re.compile(r"<\s*a\b.*?</a\s*>", re.IGNORECASE | re.DOTALL)
HREF_RE = re.compile(r"\bhref\s*=\s*([\"'])(.*?)\1", re.IGNORECASE | re.DOTALL)
MARKDOWN_LINK_RE = re.compile(
    r"(?<!!)\[[^\]]+]\(\s*(https?://[^\s)]+)\s*(?:[\"'][^)]*[\"'])?\)",
    re.IGNORECASE,
)
MARKDOWN_AUTOLINK_RE = re.compile(r"<(https?://[^>\s]+)>", re.IGNORECASE)
FENCE_RE = re.compile(r"^\s*(```|~~~)")


@dataclass
class CheckError:
    kind: str
    link: str
    detail: Optional[str] = None

    def __str__(self) -> str:
        if self.detail:
            return f"CheckError{{kind={self.kind}, link='{self.link}', detail='{self.detail}'}}"
        return f"CheckError{{kind={self.kind}, link='{self.link}'}}"


@dataclass
class CheckInfo:
    kind: str
    link: str
    detail: Optional[str] = None

    def __str__(self) -> str:
        if self.detail:
            return f"CheckInfo{{kind={self.kind}, link='{self.link}', detail='{self.detail}'}}"
        return f"CheckInfo{{kind={self.kind}, link='{self.link}'}}"


@dataclass
class Page:
    file_path: Path
    url: str
    content: str
    element_ids: Set[str]


@dataclass
class ExternalLinkResult:
    ok: bool
    detail: Optional[str]
    final_url: Optional[str]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check links in the built documentation site.")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--site-dir", help="Path to the built documentation output.")
    source.add_argument(
        "--markdown-dir",
        help="Path to React Markdown. In this mode only external links are checked.",
    )
    parser.add_argument("--link-timeout", type=int, default=12, help="Seconds per external HTTP request.")
    parser.add_argument(
        "--skip-external",
        action="store_true",
        help="Skip checks for external http/https links.",
    )
    parser.add_argument(
        "--external-allowlist",
        type=Path,
        default=DEFAULT_EXTERNAL_ALLOWLIST,
        help="File with manually verified external URLs to report as INFO.",
    )
    parser.add_argument("--verbose-found", action="store_true")
    parser.add_argument("--verbose-check", action="store_true")
    parser.add_argument("--show-content", action="store_true")
    return parser.parse_args()


def log(message: str) -> None:
    print(message, flush=True)


def encode_url_for_request(url: str) -> str:
    parts = urlsplit(url)
    if not parts.scheme:
        return quote(url, safe="/%:@!$&'()*+,;=?#[]")

    netloc = parts.netloc
    if parts.hostname:
        try:
            host = parts.hostname.encode("idna").decode("ascii")
        except UnicodeError:
            host = parts.hostname

        if ":" in host and not host.startswith("["):
            host = f"[{host}]"
        if parts.port:
            host = f"{host}:{parts.port}"

        userinfo = ""
        if parts.username:
            userinfo = quote(parts.username, safe="")
            if parts.password:
                userinfo += ":" + quote(parts.password, safe="")
            userinfo += "@"
        netloc = userinfo + host

    path = quote(parts.path, safe="/%:@!$&'()*+,;=")
    query = quote(parts.query, safe="/%:@!$&'()*+,;=?")
    fragment = quote(parts.fragment, safe="/%:@!$&'()*+,;=?")
    return urlunsplit((parts.scheme, netloc, path, query, fragment))


def request_url(url: str, timeout: int) -> Tuple[bool, Optional[str], Optional[str]]:
    request = Request(encode_url_for_request(url), headers=REQUEST_HEADERS)

    for attempt in range(1, REQUEST_ATTEMPTS + 1):
        try:
            with urlopen(request, timeout=timeout) as response:
                status = getattr(response, "status", 200)
                if 200 <= status < 400:
                    return True, None, response.geturl()
                return False, f"HTTP {status}", response.geturl()
        except HTTPError as error:
            final_url = getattr(error, "url", url)
            if 300 <= error.code < 400:
                return True, None, final_url
            return False, f"HTTP {error.code}: {error.reason}", final_url
        except (URLError, TimeoutError, OSError, UnicodeError) as error:
            if attempt == REQUEST_ATTEMPTS:
                return False, str(error), url
            time.sleep(attempt)

    raise AssertionError("unreachable")


def iter_links(content: str) -> Iterable[str]:
    for match in LINK_RE.finditer(content):
        yield match.group(0)


def without_fenced_code(content: str) -> str:
    visible_lines: List[str] = []
    fence_marker: Optional[str] = None

    for line in content.splitlines():
        match = FENCE_RE.match(line)
        if match:
            marker = match.group(1)
            if fence_marker is None:
                fence_marker = marker
            elif marker == fence_marker:
                fence_marker = None
            visible_lines.append("")
            continue

        visible_lines.append("" if fence_marker else line)

    return "\n".join(visible_lines)


def iter_markdown_external_links(content: str) -> Iterable[Tuple[str, str]]:
    visible_content = without_fenced_code(content)

    for match in MARKDOWN_LINK_RE.finditer(visible_content):
        yield match.group(0), match.group(1)

    for link in iter_links(visible_content):
        href = extract_value(link, HREF_RE)
        if href and urlparse(href).scheme.lower() in {"http", "https"}:
            yield link, href

    for match in MARKDOWN_AUTOLINK_RE.finditer(visible_content):
        yield match.group(0), match.group(1)


def extract_value(markup: str, pattern: re.Pattern[str]) -> Optional[str]:
    match = pattern.search(markup)
    if not match:
        return None
    return match.group(2)


def has_attr(markup: str, name: str, value: str) -> bool:
    pattern = re.compile(rf"\b{name}\s*=\s*([\"']){re.escape(value)}\1", re.IGNORECASE | re.DOTALL)
    return pattern.search(markup) is not None


def has_class(markup: str, class_name: str) -> bool:
    class_value = extract_value(markup, re.compile(r"\bclass\s*=\s*([\"'])(.*?)\1", re.IGNORECASE | re.DOTALL))
    if class_value is None:
        return False
    classes = class_value.split()
    return class_name in classes


def is_intentional_placeholder_link(link: str, href: Optional[str]) -> bool:
    if href == "#":
        return has_attr(link, "id", "nav-button") or re.search(
            r"\bdata-language-name\s*=",
            link,
            re.IGNORECASE | re.DOTALL,
        ) is not None

    if href == "":
        return has_class(link, "toc-h1") and has_class(link, "toc-link")

    return False


class IdParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.element_ids: Set[str] = set()
        self.duplicates: Set[str] = set()

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        for name, value in attrs:
            if name == "id" and value is not None:
                if value in self.element_ids:
                    self.duplicates.add(value)
                self.element_ids.add(value)


def parse_element_ids(content: str) -> Set[str]:
    parser = IdParser()
    parser.feed(content)
    parser.close()

    if parser.duplicates:
        duplicate_list = ", ".join(sorted(parser.duplicates))
        raise RuntimeError(f"There are duplicate ids in some HTML elements: {duplicate_list}")

    return parser.element_ids


def find_html_files(site_dir: Path) -> List[Path]:
    return sorted(path for path in site_dir.rglob("*.html") if path.is_file())


def page_url_for_file(file_path: Path, site_dir: Path) -> str:
    relative_path = file_path.relative_to(site_dir).as_posix()
    if relative_path == "index.html":
        return f"{SITE_ORIGIN}/"
    if relative_path.endswith("/index.html"):
        return f"{SITE_ORIGIN}/{relative_path[:-10]}"
    return f"{SITE_ORIGIN}/{relative_path}"


def load_page(file_path: Path, site_dir: Path, cache: Dict[Path, Page]) -> Page:
    if file_path in cache:
        return cache[file_path]

    content = file_path.read_text(encoding="utf-8", errors="replace")
    page = Page(
        file_path=file_path,
        url=page_url_for_file(file_path, site_dir),
        content=content,
        element_ids=parse_element_ids(content),
    )
    cache[file_path] = page
    return page


def fragment_exists(fragment: str, element_ids: Set[str]) -> bool:
    return fragment in element_ids or unquote(fragment) in element_ids


def resolve_local_file(site_dir: Path, url: str) -> Optional[Path]:
    parsed = urlparse(url)
    raw_path = unquote(parsed.path or "/")
    trimmed_path = raw_path.lstrip("/")

    candidates: List[Path] = []
    if not trimmed_path:
        candidates.append(site_dir / "index.html")
    else:
        base = site_dir / trimmed_path
        candidates.append(base)

        if trimmed_path.endswith("/"):
            stripped = trimmed_path.rstrip("/")
            candidates.append(site_dir / stripped / "index.html")
            candidates.append(site_dir / f"{stripped}.html")
        elif base.suffix != ".html":
            candidates.append(site_dir / f"{trimmed_path}.html")
            candidates.append(site_dir / trimmed_path / "index.html")

    seen: Set[Path] = set()
    for candidate in candidates:
        if candidate in seen:
            continue
        seen.add(candidate)
        if candidate.is_file():
            return candidate

    return None


def is_internal_url(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and (parsed.hostname or "").lower() in LOCAL_HOSTS


def is_intentional_external_reference(url: str) -> bool:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    path = parsed.path.rstrip("/")

    for ignored_host, ignored_prefix in IGNORED_EXTERNAL_PREFIXES:
        if host == ignored_host and (path == ignored_prefix or path.startswith(ignored_prefix + "/")):
            return True

    return False


def load_external_allowlist(path: Path) -> Set[str]:
    if not path.exists():
        return set()
    if not path.is_file():
        raise RuntimeError(f"External allowlist is not a file: {path}")

    allowlist: Set[str] = set()
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        value = line.strip()
        if not value or value.startswith("#"):
            continue
        parsed = urlparse(value)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise RuntimeError(f"Invalid external allowlist URL at {path}:{line_number}: {value}")
        allowlist.add(value)
    return allowlist


def check_external_link(
    url: str,
    link: str,
    timeout: int,
    external_cache: Dict[str, ExternalLinkResult],
    external_allowlist: Set[str],
) -> Tuple[Optional[CheckError], Optional[CheckInfo]]:
    if is_intentional_external_reference(url):
        return None, None
    if url in external_allowlist:
        return None, CheckInfo("EXTERNAL_LINK_ALLOWLISTED", link, url)

    if url in external_cache:
        result = external_cache[url]
    else:
        ok, error, final_url = request_url(url, timeout)
        result = ExternalLinkResult(ok=ok, detail=error, final_url=final_url)
        external_cache[url] = result

    if result.ok:
        return None, None

    detail = result.detail
    if result.final_url and result.final_url != url:
        detail = f"{detail}; final_url={result.final_url}"
    if result.detail and result.detail.startswith("HTTP 429"):
        return None, CheckInfo("EXTERNAL_LINK_RATE_LIMITED", link, detail)
    return CheckError("EXTERNAL_LINK_BROKEN", link, detail), None


def check_internal_link(
    url: str,
    link: str,
    site_dir: Path,
    page_cache: Dict[Path, Page],
) -> Optional[CheckError]:
    parsed = urlparse(url)
    fragment = parsed.fragment
    target_file = resolve_local_file(site_dir, url)

    if target_file is None:
        return CheckError("INTERNAL_LINK_BROKEN", link, f"target page not found: {parsed.path or '/'}")

    try:
        target_page = load_page(target_file, site_dir, page_cache)
    except Exception as error:
        return CheckError("INTERNAL_LINK_BROKEN", link, str(error))

    if fragment and not fragment_exists(fragment, target_page.element_ids):
        return CheckError("INTERNAL_ANCHOR_BROKEN", link, fragment)

    return None


def check_links_for_page(
    page: Page,
    site_dir: Path,
    args: argparse.Namespace,
    page_cache: Dict[Path, Page],
    external_cache: Dict[str, ExternalLinkResult],
    external_allowlist: Set[str],
) -> Tuple[List[CheckError], List[CheckInfo], int, int]:
    links = list(iter_links(page.content))
    if args.show_content:
        print(f"[{page.file_path.relative_to(site_dir)}] content:")
        print(page.content)
    if args.verbose_found:
        print(f"[{page.file_path.relative_to(site_dir)}] links={len(links)}")
        for link in links:
            print(link)

    errors: List[CheckError] = []
    infos: List[CheckInfo] = []
    skipped = 0

    for link in links:
        error: Optional[CheckError] = None
        info: Optional[CheckInfo] = None
        href = extract_value(link, HREF_RE)

        if href is None or href.strip() == "":
            href = "" if href is not None else None
            if not is_intentional_placeholder_link(link, href):
                error = CheckError("LINK_HREF_ABSENT_OR_BLANK", link)
        else:
            href = href.strip()
            parsed_href = urlparse(href)

            if parsed_href.scheme.lower() in IGNORED_SCHEMES:
                skipped += 1
            elif href.startswith("#"):
                fragment = href[1:]
                if is_intentional_placeholder_link(link, href):
                    skipped += 1
                elif not fragment_exists(fragment, page.element_ids):
                    error = CheckError("INTERNAL_ANCHOR_BROKEN", link, fragment)
            else:
                absolute_url = urljoin(page.url, href)
                parsed_absolute = urlparse(absolute_url)

                if parsed_absolute.scheme not in {"http", "https"}:
                    skipped += 1
                elif is_internal_url(absolute_url):
                    error = check_internal_link(absolute_url, link, site_dir, page_cache)
                elif args.skip_external:
                    skipped += 1
                else:
                    error, info = check_external_link(
                        absolute_url,
                        link,
                        args.link_timeout,
                        external_cache,
                        external_allowlist,
                    )
                    if info:
                        infos.append(info)

        if args.verbose_check:
            result = str(error) if error else (str(info) if info else "OK")
            print(link + " - " + result)

        if error:
            errors.append(error)

    return errors, infos, len(links), skipped


def check_markdown_links(
    markdown_dir: Path,
    args: argparse.Namespace,
    external_allowlist: Set[str],
) -> Tuple[List[CheckError], List[CheckInfo], int, int]:
    errors: List[CheckError] = []
    infos: List[CheckInfo] = []
    external_cache: Dict[str, ExternalLinkResult] = {}
    checked_links = 0
    checked_files = 0

    markdown_files = sorted(path for path in markdown_dir.rglob("*.md") if path.is_file())
    if not markdown_files:
        raise RuntimeError(f"No Markdown files found under: {markdown_dir}")

    for markdown_file in markdown_files:
        checked_files += 1
        content = markdown_file.read_text(encoding="utf-8", errors="replace")

        for markup, url in iter_markdown_external_links(content):
            checked_links += 1
            if args.skip_external:
                continue
            error, info = check_external_link(
                url,
                f"{markdown_file.relative_to(markdown_dir)}: {markup}",
                args.link_timeout,
                external_cache,
                external_allowlist,
            )
            if error:
                errors.append(error)
            if info:
                infos.append(info)
            if args.verbose_check:
                result = str(error) if error else (str(info) if info else "OK")
                print(f"{markdown_file.relative_to(markdown_dir)}: {markup} - {result}")

    log(f"Checked Markdown files: {checked_files}")
    log(
        "Checked external links: "
        f"total={checked_links}, unique={len(external_cache)}, "
        f"infos={len(infos)}, errors={len(errors)}"
    )
    return errors, infos, checked_links, checked_files


def main() -> int:
    args = parse_args()
    external_allowlist = load_external_allowlist(args.external_allowlist)

    if args.markdown_dir:
        markdown_dir = Path(args.markdown_dir)
        if not markdown_dir.exists():
            raise RuntimeError(f"Markdown directory does not exist: {markdown_dir}")
        if not markdown_dir.is_dir():
            raise RuntimeError(f"Markdown path is not a directory: {markdown_dir}")

        log("Check external links in " + str(markdown_dir))
        errors, infos, _, _ = check_markdown_links(markdown_dir, args, external_allowlist)

        if infos:
            print("INFO FOUND: " + str(len(infos)))
            for info in infos:
                print(info)

        if not errors:
            print("There is no errors found")
            return 0

        print("ERRORS FOUND: " + str(len(errors)))
        for error in errors:
            print(error)
        return 1

    site_dir = Path(args.site_dir or "build")

    if not site_dir.exists():
        raise RuntimeError(f"Site directory does not exist: {site_dir}")
    if not site_dir.is_dir():
        raise RuntimeError(f"Site path is not a directory: {site_dir}")

    pages = find_html_files(site_dir)
    if not pages:
        raise RuntimeError(f"No HTML files found under: {site_dir}")

    log("Check links in " + str(site_dir))
    page_cache: Dict[Path, Page] = {}
    external_cache: Dict[str, ExternalLinkResult] = {}
    errors: List[CheckError] = []
    infos: List[CheckInfo] = []
    total_links = 0
    skipped = 0

    for page_file in pages:
        page = load_page(page_file, site_dir, page_cache)
        page_errors, page_infos, page_links, page_skipped = check_links_for_page(
            page,
            site_dir,
            args,
            page_cache,
            external_cache,
            external_allowlist,
        )
        errors.extend(page_errors)
        infos.extend(page_infos)
        total_links += page_links
        skipped += page_skipped

    log(f"Checked pages: {len(pages)}")
    log(f"Checked links: total={total_links}, skipped={skipped}, infos={len(infos)}, errors={len(errors)}")

    if infos:
        print("INFO FOUND: " + str(len(infos)))
        for info in infos:
            print(info)

    if not errors:
        print("There is no errors found")
        return 0

    print("ERRORS FOUND: " + str(len(errors)))
    for error in errors:
        print(error)
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("Interrupted", file=sys.stderr)
        sys.exit(130)
    except Exception as error:
        print("ERROR: " + str(error), file=sys.stderr)
        sys.exit(2)
