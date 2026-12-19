"""Publish the same rows as the accessible HTML tables, including reconciliation notes."""
import csv
import html
import io
import json
import re
from pathlib import Path

SLUGS = {
    "compare": "adult-ckd treated-kidney-failure",
    "diabetes": "fasting-glucose glucose-care",
    "risk": "lipids blood-pressure excess-weight",
    "causes": "kidney-failure-causes",
    "dialysis": "dialysis-age registry-comparison hepatitis",
    "deaths": "leading-causes kidney-deaths",
    "philhealth": "paid-claims",
    "children": "pediatric-ckd pediatric-transplants",
    "new-hd-regions": "regional-hd regional-dialysis",
    "nephrologists": "regional-nephrologists",
    "ages": "regional-age-groups",
    "regional-deaths": "regional-mortality",
    "regional-heart": "cardiovascular-mortality",
    "regional-infections": "infection-mortality",
    "provinces": "provincial-dialysis-centers",
}


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', '', value)).split())


def publish(page, root, url, check):
    origin = url.rsplit('/', 1)[0]
    org = {"@type": "Organization", "name": "Renal Care Matters", "url": origin + "/"}
    datasets, links = [], []
    directory = Path('data/observatory')
    if not check:
        (root / directory).mkdir(parents=True, exist_ok=True)
    for anchor, names in SLUGS.items():
        section = page.split('id="' + anchor + '"', 1)[1].split('</section>', 1)[0]
        tables = re.findall(r'<table>(.*?)</table>', section, re.S)
        if len(tables) != len(names.split()):
            raise ValueError('Review CSV mappings for ' + anchor)
        for slug, table in zip(names.split(), tables):
            title = plain(table.split('</caption>')[0])
            path = directory / (slug + '.csv')
            link = url + '#' + anchor
            stream = io.StringIO()
            writer = csv.writer(stream, lineterminator="\n")
            for i, row in enumerate(re.findall(r'<tr[^>]*>(.*?)</tr>', table, re.S)):
                cells = [plain(v) for v in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', row, re.S)]
                cells = ["'" + v if re.match(r'[=+@-]', v) and not re.fullmatch(r'-[0-9.]+', v) else v for v in cells]
                writer.writerow(cells + (['Table', 'Source and notes'] if not i else [title, link]))
            content = stream.getvalue().encode('utf-8-sig')
            if check:
                if (root / path).read_bytes() != content:
                    raise ValueError('Stale download ' + slug)
            else:
                (root / path).write_bytes(content)
            links.append(f'<li><a href="/{path}" download>{html.escape(title)} (CSV)</a> · <a href="#{anchor}">Notes</a></li>')
            coverage = {}
            if anchor != "compare":
                coverage["spatialCoverage"] = {"@type": "Country", "name": "Philippines"}
            years = sorted(set(re.findall(r'\b(?:19|20)\d{2}\b', title)))
            if len(years) == 1 and slug in {"adult-ckd", "paid-claims", "blood-pressure", "pediatric-ckd"}:
                coverage["temporalCoverage"] = years[0]
            datasets.append({**coverage, "@type": "Dataset", "name": title, "url": link,
                             "@id": url + "#dataset-" + slug, "creator": org,
                             "description": title + ". Compiled by Renal Care Matters. See the linked Observatory section for definitions, source references and coverage limits.",
                             "distribution": {"@type": "DataDownload", "encodingFormat": "text/csv",
                                              "contentUrl": origin + '/' + str(path)}})
    catalog = {"@type": "DataCatalog", "name": "Philippine Kidney Health Statistics",
               "url": url, "publisher": org, "dataset": datasets}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": name, "item": href}
        for i, (name, href) in enumerate([(org["name"], origin + "/"), ("Kidney Health Observatory", url)], 1)]}
    schema = json.dumps({"@context": "https://schema.org", "@graph": [catalog, crumbs]}, ensure_ascii=False).replace('<', r'\u003c')
    page = page.replace('</head>', f'<script type="application/ld+json">{schema}</script>\n</head>', 1)
    downloads = ('<details class="hs-how" id="dataset-downloads"><summary>Download full data tables (CSV)</summary>'
                 '<p>Each file includes the displayed values, table title and a link to the source notes. '
                 'Check the year and units before comparing rows. A dash or blank does not mean zero. '
                 'For APA or Vancouver citations, choose Export and cite on a chart. Cite the original source alongside the Observatory compilation.</p>'
                 '<ul>' + ''.join(links) + '</ul></details>')
    return page.replace('<h2 id="h-src">Sources and notes</h2>', '<h2 id="h-src">Sources and notes</h2>' + downloads)
