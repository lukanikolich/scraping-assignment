import hashlib
import os
import pathlib
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup, Tag


def _is_valid_href(href: str, company_url: str | None) -> bool:
    """
    Check if the href is a valid link for the company's website.

    A valid link:
    - Is the main page link (like "/", "#", or an empty string).
    - Belongs to the same website as company_url.
    - Does not have a fragment (like "#section").
    """
    if href in {"", "/", "#", "./", "../"}:
        return True

    if not company_url:
        return False

    company = urlparse(company_url)
    target = urlparse(urljoin(company_url, href))

    same_origin = company.netloc == target.netloc
    root_path = target.path.rstrip("/") in {"", "/", company.path.rstrip("/")}
    no_fragment = target.fragment == ""

    return same_origin and root_path and no_fragment


def _looks_like_logo(tag: Tag) -> bool:
    """Check if any attribute contains 'logo'."""
    return any("logo" in str(v).lower() for v in tag.attrs.values())


def _ensure_dir(path: str | os.PathLike) -> pathlib.Path:
    """Create folder if it doesn't exist and return Path object."""
    p = pathlib.Path(path).expanduser().resolve()
    p.mkdir(parents=True, exist_ok=True)
    return p


def _write_svg(raw_svg: str, asset_dir: str) -> str:
    """
    Save raw_svg to asset_dir and return the relative path.
    """
    dst_dir  = _ensure_dir(asset_dir)
    digest   = hashlib.sha1(raw_svg.encode()).hexdigest()[:10]
    filename = f"logo_{digest}.svg"
    file     = dst_dir / filename
    if not file.exists():
        file.write_text(raw_svg, encoding="utf-8")
    return str(file.relative_to(pathlib.Path.cwd()))

def _svg_src(svg: Tag, company_url: str | None) -> str:
    """
    Get the best "source" for an <svg> logo.

    - If the SVG links to an external asset via <use> or <image>, return its absolute URL.
    - Otherwise, treat it as inline SVG and save it as a file in the 'assets' directory.
    """
    ref_tag = (
        svg.find("use", href=True) or
        svg.find("use", attrs={"xlink:href": True}) or
        svg.find("image", href=True) or
        svg.find("image", attrs={"xlink:href": True})
    )

    if ref_tag:
        ref_href = ref_tag.get("href") or ref_tag.get("xlink:href")
        return urljoin(company_url or "", ref_href)

    svg_markup = str(svg)
    return _write_svg(svg_markup, 'assets')


def find_company_logo(
    html: str,
    company_url: str | None = None,
) -> str:
    """
    Find the company's logo from the given HTML content.

    This function searches for image and SVG elements that are likely to be logos
    within anchor tags. It returns the first unique logo source found.
    """
    soup = BeautifulSoup(html, "html.parser")

    anchors = [
        a for a in soup.find_all("a", href=True) if _is_valid_href(a["href"], company_url)
    ]

    logo_imgs = [
        img for a in anchors for img in a.find_all("img") if _looks_like_logo(img)
    ]

    srcs: list[str] = [
        urljoin(company_url, img.get("src", "")) if (company_url and not img.get("src", "").startswith("http")) else img.get("src", "")
        for img in logo_imgs
        if img.get("src")
    ]

    if not srcs:
        logo_svgs = [
            svg for a in anchors for svg in a.find_all("svg")
        ]

        srcs = [
            _svg_src(svg, company_url=company_url) for svg in logo_svgs
        ]

    seen: set[str] = set()
    unique_srcs: list[str] = []
    for s in srcs:
        if s not in seen:
            unique_srcs.append(s)
            seen.add(s)

    if not unique_srcs:
        return ""

    return unique_srcs[0]
