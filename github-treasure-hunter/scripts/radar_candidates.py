#!/usr/bin/env python3
"""尋寶雷達候選：GitHub 今日熱門榜 + 最近 N 天新建、星數最高的項目。只用標準庫和 GitHub 官方命令行 gh。

用法：python3 radar_candidates.py [--days 7] [--limit 30] [--since daily|weekly]
輸出：JSON（stdout）。flags 字段只是提醒，篩選由智能體按用戶的方向和安全清單來做。
"""
import argparse, datetime, html, json, re, subprocess, sys, urllib.request

FLAG_WORDS = {
    'adult': ['hentai', 'porn', 'nsfw', 'adult', '成人', 'uncensored'],
    'attack': ['red team', 'exploit', 'malware', 'ransomware', 'hacking agent', 'phishing', 'stealer', 'ddos', 'crack'],
}


def flags(text):
    t = (text or '').lower()
    return [k for k, words in FLAG_WORDS.items() if any(w in t for w in words)]


def trending(since):
    req = urllib.request.Request(f'https://github.com/trending?since={since}', headers={'User-Agent': 'Mozilla/5.0 (radar_candidates)'})
    page = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
    out = []
    for block in re.findall(r'<article class="Box-row">(.*?)</article>', page, re.S):
        m = re.search(r'<h2[^>]*>\s*<a[^>]*href="/([^"]+)"', block)
        if not m:
            continue
        repo = m.group(1).strip()
        d = re.search(r'<p class="[^"]*col-9[^"]*">(.*?)</p>', block, re.S)
        desc = html.unescape(re.sub(r'<[^>]+>', '', d.group(1)).strip()) if d else ''
        g = re.search(r'([\d,]+)\s+stars (?:today|this week|this month)', block)
        gain = int(g.group(1).replace(',', '')) if g else None
        out.append({'repo': repo, 'url': f'https://github.com/{repo}', 'description': desc, 'stars_gained': gain, 'flags': flags(repo + ' ' + desc)})
    return out


def new_repos(days, limit):
    since = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
    raw = subprocess.check_output(['gh', 'search', 'repos', '--created', f'>{since}', '--sort', 'stars', '--order', 'desc',
                                   '--limit', str(limit), '--json', 'fullName,description,stargazersCount,createdAt,url,language,license'])
    out = []
    for r in json.loads(raw):
        out.append({'repo': r['fullName'], 'url': r['url'], 'description': r.get('description') or '', 'stars': r['stargazersCount'],
                    'created': r['createdAt'][:10], 'language': r.get('language'), 'license': (r.get('license') or {}).get('key'),
                    'flags': flags(r['fullName'] + ' ' + (r.get('description') or ''))})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--days', type=int, default=7)
    ap.add_argument('--limit', type=int, default=30)
    ap.add_argument('--since', default='daily', choices=['daily', 'weekly', 'monthly'])
    a = ap.parse_args()
    result = {'date': datetime.date.today().isoformat()}
    try:
        result['trending'] = trending(a.since)
    except Exception as e:  # 熱門榜拿不到不影響另一半
        result['trending'] = []
        result['trending_error'] = str(e)
    try:
        result['new_repos'] = new_repos(a.days, a.limit)
    except Exception as e:
        result['new_repos'] = []
        result['new_repos_error'] = f'{e}（先確認 gh 已安裝並已登錄：gh auth status）'
    json.dump(result, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == '__main__':
    main()
