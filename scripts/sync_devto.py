import json
import re
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
USER = 'damiensavoldelli'


def fetch_articles():
    articles = []
    for page in range(1, 101):
        url = f'https://dev.to/api/articles?username={USER}&per_page=100&page={page}'
        with urlopen(Request(url, headers={'User-Agent': 'GitHub-Portfolio-Sync', 'Accept': 'application/json'}), timeout=30) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError('Unexpected API response')
        articles.extend(batch)
        if len(batch) < 100:
            break
    else:
        raise ValueError('Pagination limit exceeded')
    if not articles:
        raise ValueError('Empty article list; preserving existing content')
    return sorted({a['id']: a for a in articles}.values(), key=lambda a: a['published_at'], reverse=True)


def update(text, heading, next_heading, articles):
    pattern = re.compile(r'(^' + re.escape(heading) + r'\n\n).*?(?=\n\n' + re.escape(next_heading) + r'$)', re.M | re.S)
    lines = []
    for a in articles:
        url = a['url']
        parsed = urlsplit(url)
        if parsed.scheme != 'https' or parsed.netloc != 'dev.to' or not parsed.path.startswith('/' + USER + '/') or re.search(r'[\s<>]', url):
            raise ValueError('Unexpected article URL')
        title = re.sub(r'([\\`*_\[\]<>])', r'\\\1', ' '.join(a['title'].split()))
        lines.append(f'- [{title}](<{url}>)')
    result, count = pattern.subn(lambda m: m[1] + '\n'.join(lines), text)
    if count != 1:
        raise ValueError('Expected exactly one published articles section')
    return result


def main():
    articles = fetch_articles()
    updates = []
    for name, heading, end in [('README.md', '**Published articles**', '**Articles in preparation**'), ('README.fr.md', '**Articles publiés**', '**Articles en préparation**')]:
        path = ROOT / name
        original = path.read_text(encoding='utf-8')
        revised = update(original, heading, end, articles)
        updates.append((path, original, revised))
    for path, original, revised in updates:
        if original != revised:
            path.write_text(revised, encoding='utf-8')


if __name__ == '__main__':
    main()
