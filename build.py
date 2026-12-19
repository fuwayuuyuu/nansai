#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""なんさい？早見表 — 生年月日から年齢・学年・干支・星座がわかる早見表サイトの生成器。

出力: ./site/   (GitHub Pages にそのまま載せる静的HTML)
"""
from datetime import date
from pathlib import Path
import html

TODAY = date.today()
SITE = "なんさい？早見表"
BASE = "https://fuwayuuyuu.github.io/nansai"
OUT = Path(__file__).resolve().parent / "docs"

YEAR_MIN, YEAR_MAX = 1920, 2026
FY_NOW = TODAY.year  # 12月なので年度=年

ETO = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
KAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
SEIZA = [
    (1, 20, "aquarius", "水瓶座"),
    (2, 19, "pisces", "魚座"),
    (3, 21, "aries", "牡羊座"),
    (4, 20, "taurus", "牡牛座"),
    (5, 21, "gemini", "双子座"),
    (6, 22, "cancer", "蟹座"),
    (7, 23, "leo", "獅子座"),
    (8, 23, "virgo", "乙女座"),
    (9, 23, "libra", "天秤座"),
    (10, 24, "scorpio", "蠍座"),
    (11, 23, "sagittarius", "射手座"),
    (12, 22, "capricorn", "山羊座"),
]
SEIZA_ALL = [("capricorn", "山羊座")] + [(s, n) for _, _, s, n in SEIZA[:-1]]


def seiza_of(m, d):
    key = m * 100 + d
    cur = ("capricorn", "山羊座")
    for sm, sd, slug, name in SEIZA:
        if sm * 100 + sd <= key:
            cur = (slug, name)
        else:
            break
    return cur


def era_label(y):
    if y >= 2019:
        n, name = y - 2018, "令和"
    elif y >= 1989:
        n, name = y - 1988, "平成"
    elif y >= 1926:
        n, name = y - 1925, "昭和"
    else:
        n, name = y - 1911, "大正"
    return f"{name}元年" if n == 1 else f"{name}{n}年"


def eto_of(y):
    return KAN[(y - 4) % 10] + ETO[(y - 4) % 12], ETO[(y - 4) % 12]


def age_at(bd, ref=None):
    ref = ref or TODAY
    return ref.year - bd.year - ((ref.month, ref.day) < (bd.month, bd.day))


def cohort_entry(bd):
    """小学校入学の年度（4月2日〜翌4月1日が同じ学年）"""
    if (bd.month, bd.day) <= (4, 1):
        return bd.year + 6
    return bd.year + 7


def grade_label(fy, entry):
    idx = fy - entry
    if idx < 0:
        return "未就学"
    if idx <= 5:
        return f"小学{idx + 1}年"
    if idx <= 8:
        return f"中学{idx - 5}年"
    if idx <= 11:
        return f"高校{idx - 8}年"
    if idx <= 15:
        return f"大学{idx - 11}年"
    return "卒業済み"


def milest (y):
    rows = [(18, "成人"), (20, "二十歳"), (60, "還暦"), (70, "古希"), (77, "喜寿"),
            (80, "傘寿"), (88, "米寿"), (90, "卒寿"), (99, "白寿"), (100, "百寿")]
    return [(label, f"{y + a}年") for a, label in rows]


CSS = """
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI","Hiragino Sans","Noto Sans JP",sans-serif;color:#1c2434;background:#f6f7fb;line-height:1.7}
header{background:#1d2b53;color:#fff;padding:14px 18px}
header a{color:#fff;text-decoration:none;font-weight:700}
main{max-width:820px;margin:0 auto;padding:22px 18px 60px}
h1{font-size:1.5em;line-height:1.4;margin:.2em 0 .5em}
h2{font-size:1.15em;margin:1.8em 0 .4em;border-left:5px solid #3b6ea5;padding-left:.5em}
a{color:#1a5fb4}
.lead{background:#fff;border-radius:10px;padding:16px;box-shadow:0 1px 3px rgba(0,0,0,.08)}
table{border-collapse:collapse;width:100%;background:#fff;border-radius:8px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.08)}
th,td{border-bottom:1px solid #e6e9f0;padding:9px 10px;text-align:left;font-size:.95em}
th{background:#eef2f9;font-weight:600}
.big{font-size:1.6em;font-weight:800;color:#1a5fb4}
nav.links{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
nav.links a{background:#fff;border:1px solid #d7deea;border-radius:8px;padding:6px 10px;text-decoration:none;font-size:.9em}
nav.links a:hover{background:#eaf1fb}
footer{margin-top:40px;font-size:.85em;color:#5b6475}
footer a{margin-right:12px}
.calc{background:#fff;border-radius:10px;padding:16px;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.calc input{padding:8px;font-size:1em;border:1px solid #cdd5e2;border-radius:6px}
.calc button{padding:8px 14px;border:0;border-radius:6px;background:#1a5fb4;color:#fff;font-weight:700;cursor:pointer}
#res{margin-top:12px;font-weight:700}
"""


def shell(title, desc, body, path):
    canon = f"{BASE}/{path}" if path else f"{BASE}/"
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<style>{CSS}</style>
</head>
<body>
<header><a href="/nansai/">なんさい？早見表</a></header>
<main>
{body}
<footer>
<a href="/nansai/">トップ</a><a href="/nansai/gakunen/">学年早見表</a><a href="/nansai/eto/">干支</a><a href="/nansai/seiza/">星座</a><a href="/nansai/about.html">運営者情報</a><a href="/nansai/privacy.html">プライバシーポリシー</a>
</footer>
</main>
</body>
</html>
"""


def w(path, text):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def write_index(urls):
    years_links = "".join(
        f'<a href="born/{y}/">{y}年</a>' for y in range(YEAR_MIN, YEAR_MAX + 1)
    )
    body = f"""
<h1>生年月日から年齢・学年・干支・星座がわかる早見表</h1>
<p class="lead">{TODAY.strftime('%-d') if False else TODAY.year}年{TODAY.month}月{TODAY.day}日時点の年齢・学年・干支・星座を、生年月日からまとめて確認できます。</p>

<h2>生年月日を入れて調べる</h2>
<div class="calc">
  <label>生年月日 <input type="date" id="bd" value="1990-04-01"></label>
  <button id="go" type="button">調べる</button>
  <div id="res"></div>
</div>

<h2>年別で探す（{YEAR_MIN}〜{YEAR_MAX}年）</h2>
<nav class="links">{years_links}</nav>

<h2>学年早見表</h2>
<p><a href="gakunen/">年度別の学年早見表（何年度生まれが何年生か）</a></p>

<h2>干支・星座</h2>
<p><a href="eto/">干支（十二支・十干）の一覧</a> ／ <a href="seiza/">12星座の一覧</a></p>

<script>
(function () {{
  function ageAt(bd, ref) {{
    return ref.getFullYear() - bd.getFullYear() - ((ref.getMonth() < bd.getMonth() || (ref.getMonth() === bd.getMonth() && ref.getDate() < bd.getDate())) ? 1 : 0);
  }}
  function entryOf(bd) {{
    var m = bd.getMonth() + 1, d = bd.getDate();
    return bd.getFullYear() + ((m < 4 || (m === 4 && d === 1)) ? 6 : 7);
  }}
  function grade(fy, e) {{
    var i = fy - e;
    if (i < 0) return "未就学";
    if (i <= 5) return "小学" + (i + 1) + "年";
    if (i <= 8) return "中学" + (i - 5) + "年";
    if (i <= 11) return "高校" + (i - 8) + "年";
    if (i <= 15) return "大学" + (i - 11) + "年";
    return "卒業済み";
  }}
  document.getElementById("go").addEventListener("click", function () {{
    var v = document.getElementById("bd").value;
    if (!v) return;
    var p = v.split("-").map(Number);
    var bd = new Date(p[0], p[1] - 1, p[2]);
    var now = new Date({TODAY.year}, {TODAY.month - 1}, {TODAY.day});
    var a = ageAt(bd, now);
    var e = entryOf(bd);
    document.getElementById("res").textContent =
      "年齢: " + a + "歳 ／ " + {TODAY.year} + "年度: " + grade({FY_NOW}, e) + "（小学校入学: " + e + "年度）";
  }});
}})();
</script>
"""
    w("index.html", shell(f"{SITE}｜生年月日から年齢・学年・干支・星座", "生年月日から現在の年齢・学年・干支・星座を確認できる早見表。年別・月別ページで一覧できます。", body, ""))


def write_year_page(y):
    a1 = age_at(date(y, 1, 1))
    a2 = age_at(date(y, 12, 31))
    if a1 == a2:
        age_txt = f"<span class='big'>{a1}歳</span>"
    else:
        age_txt = f"<span class='big'>{a2}歳〜{a1}歳</span>"
    e1 = cohort_entry(date(y, 1, 1))   # 1/1〜4/1生まれ
    e2 = cohort_entry(date(y, 4, 2))   # 4/2〜12/31生まれ
    g1 = grade_label(FY_NOW, e1)
    g2 = grade_label(FY_NOW, e2)
    eto, eto1 = eto_of(y)
    rows = ""
    for label, rng, e, g in (
        ("1月1日〜4月1日生まれ", f"{y}年1月1日〜4月1日", e1, g1),
        ("4月2日〜12月31日生まれ", f"{y}年4月2日〜12月31日", e2, g2),
    ):
        rows += (f"<tr><td>{rng}</td><td>{g}</td><td>{e}年度</td>"
                 f"<td>{e + 6}年3月</td><td>{e + 9}年3月</td><td>{e + 12}年3月</td><td>{e + 16}年3月</td></tr>")

    ms = "".join(f'<a href="{m:02d}/">{y}年{m}月生まれ</a>' for m in range(1, 13))
    prev_n = f'<a href="../{y - 1}/">{y - 1}年生まれ</a>' if y > YEAR_MIN else ""
    next_n = f'<a href="../{y + 1}/">{y + 1}年生まれ</a>' if y < YEAR_MAX else ""
    gak = "".join(
        f'<tr><td>{t}</td><td>{yr}</td></tr>' for t, yr in milest(y)
    )
    body = f"""
<h1>{y}年（{era_label(y)}）生まれは何歳？</h1>
<p class="lead">{y}年生まれの人は、{TODAY.year}年{TODAY.month}月{TODAY.day}日現在で {age_txt} です。<br>干支は <strong>{eto}（{eto1}年）</strong>。</p>

<h2>{y}年生まれの学年（{FY_NOW}年度）</h2>
<table>
<tr><th>生年月日</th><th>{FY_NOW}年度の学年</th><th>小学校入学</th><th>小学校卒業</th><th>中学校卒業</th><th>高校卒業</th><th>大学卒業</th></tr>
{rows}
</table>
<p>※4月2日〜翌年4月1日生まれが同じ学年になります。</p>

<h2>{y}年生まれの節目の年齢</h2>
<table>
<tr><th>節目</th><th>その年</th></tr>
{gak}
</table>

<h2>{y}年の月別ページ</h2>
<nav class="links">{ms}</nav>

<nav class="links">{prev_n}{next_n}</nav>
"""
    title = f"{y}年（{era_label(y)}）生まれは何歳？学年・干支早見表"
    desc = f"{y}年生まれは現在{a2}〜{a1}歳。学年（{FY_NOW}年度）・小学校入学年度・高校卒業・大学卒業・干支（{eto}）を早見表で。"
    w(f"born/{y}/index.html", shell(title, desc, body, f"born/{y}/"))


def write_month_page(y, m):
    """月内の日ごとに年齢・学年・星座をまとめる"""
    import calendar
    last = calendar.monthrange(y, m)[1]
    groups = {}
    for d in range(1, last + 1):
        bd = date(y, m, d)
        a = age_at(bd)
        e = cohort_entry(bd)
        g = grade_label(FY_NOW, e)
        sz = seiza_of(m, d)
        key = (a, g, e, sz[1])
        if key not in groups:
            groups[key] = [d, d]
        else:
            groups[key][1] = d
    rows = ""
    for (a, g, e, szname), (d1, d2) in groups.items():
        rng = f"{y}年{m}月{d1}日" if d1 == d2 else f"{y}年{m}月{d1}日〜{d2}日"
        rows += f"<tr><td>{rng}</td><td>{a}歳</td><td>{g}</td><td>{e}年度</td><td>{szname}</td></tr>"
    eto, eto1 = eto_of(y)
    prev_m = f"{m - 1:02d}" if m > 1 else None
    next_m = f"{m + 1:02d}" if m < 12 else None
    navs = '<a href="../">' + f"{y}年生まれのページ</a>"
    if prev_m:
        navs += f'<a href="../{prev_m}/">{y}年{m - 1}月生まれ</a>'
    if next_m:
        navs += f'<a href="../{next_m}/">{y}年{m + 1}月生まれ</a>'
    body = f"""
<h1>{y}年{m}月生まれは何歳？</h1>
<p class="lead">{y}年{m}月生まれの人は、{TODAY.year}年{TODAY.month}月{TODAY.day}日現在で <strong>{'〜'.join(sorted({str(k[0]) for k in groups}, key=int))}歳</strong> です。<br>
干支: <strong>{eto}</strong>（{eto1}年）／ 元号: <strong>{era_label(y)}</strong></p>

<h2>生まれた日ごとの年齢・学年・星座</h2>
<table>
<tr><th>生年月日</th><th>年齢</th><th>{FY_NOW}年度の学年</th><th>小学校入学</th><th>星座</th></tr>
{rows}
</table>

<h2>この月生まれの人の入学・卒業</h2>
<p>小学校入学: {cohort_entry(date(y, m, min(2 if m == 4 else 1, last)))}年度ごろ（4月1日以前と4月2日以降で1年変わります）</p>

<nav class="links">{navs}</nav>
"""
    title = f"{y}年{m}月生まれは何歳？学年・星座・干支"
    desc = f"{y}年{m}月生まれの現在の年齢、{FY_NOW}年度の学年、星座、干支（{eto}）を日付ごとに早見。"
    w(f"born/{y}/{m:02d}/index.html", shell(title, desc, body, f"born/{y}/{m:02d}/"))


def write_gakunen():
    # 学年早見表: 年度 E → 生年月日範囲
    rows = ""
    entries = range(2000, 2036)
    for e in entries:
        b1 = f"{e - 6}年4月1日" if False else ""
        # E年度 小1 = (E-7)年4月2日 〜 (E-6)年4月1日
        y0, y1 = e - 7, e - 6
        rows += f'<tr><td><a href="{e}/">{e}年度</a></td><td>{y0}年4月2日〜{y1}年4月1日</td><td>{grade_label(e, e)}</td></tr>'
    body = f"""
<h1>学年早見表（年度別）</h1>
<p class="lead">その年度に小学校へ入学するのは、前年4月2日〜その年4月1日生まれの人です。</p>
<table>
<tr><th>入学年度</th><th>小学1年生になる人の生年月日</th><th>（参考）その年度の学年</th></tr>
{rows}
</table>
"""
    w("gakunen/index.html", shell("学年早見表（年度別）｜なんさい？早見表", "何年度に小学校へ入学するかの生年月日早見表。", body, "gakunen/"))

    for e in entries:
        y0, y1 = e - 7, e - 6
        # 各学年の生年月日
        rr = ""
        for i, name in enumerate(["小学1年", "小学2年", "小学3年", "小学4年", "小学5年", "小学6年",
                                   "中学1年", "中学2年", "中学3年", "高校1年", "高校2年", "高校3年",
                                   "大学1年"]):
            a = y0 - i
            b = y1 - i
            rr += f"<tr><td>{name}</td><td>{a}年4月2日〜{b}年4月1日</td></tr>"
        body = f"""
<h1>{e}年度 学年早見表</h1>
<p class="lead">{e}年度に小学校へ入学するのは <strong>{y0}年4月2日〜{y1}年4月1日</strong> 生まれの人です。</p>
<table>
<tr><th>学年</th><th>生年月日の範囲</th></tr>
{rr}
</table>
<nav class="links"><a href="../">学年早見表の一覧へ</a></nav>
"""
        w(f"gakunen/{e}/index.html", shell(f"{e}年度 学年早見表｜生年月日が何学年か", f"{e}年度の学年早見表。{y0}年4月2日〜{y1}年4月1日生まれが小学1年生。", body, f"gakunen/{e}/"))


def write_eto():
    rows = ""
    for i, name in enumerate(ETO):
        rows += f'<tr><td>{name}年</td><td>{2000 + ((i - (2000 - 4)) % 12) }</td></tr>'
    # simple eto listing per year
    yr_rows = ""
    for y in range(1980, 2036):
        et, et1 = eto_of(y)
        yr_rows += f'<tr><td>{y}年</td><td>{et}</td><td><a href="../born/{y}/">{y}年生まれ</a></td></tr>'
    body = f"""
<h1>干支（十干・十二支）早見表</h1>
<p class="lead">年ごとの干支（例: 1990年は庚午・午年）の一覧です。</p>
<table>
<tr><th>西暦</th><th>干支</th><th>年別ページ</th></tr>
{yr_rows}
</table>
"""
    w("eto/index.html", shell("干支早見表（十干・十二支）｜なんさい？早見表", "西暦と干支（十干十二支）の対応早見表。", body, "eto/"))


def write_seiza():
    rows = ""
    for slug, name in SEIZA_ALL:
        start = next(((sm, sd) for sm, sd, s, n in SEIZA if s == slug), (0, 0))
        rows += f"<tr><td>{name}</td><td>{start[0]}月{start[1]}日〜</td></tr>"
    body = f"""
<h1>12星座の早見表</h1>
<p class="lead">生まれた月日から星座を調べられます。</p>
<table>
<tr><th>星座</th><th>期間（目安）</th></tr>
{rows}
</table>
<nav class="links"><a href="../">トップへ</a></nav>
"""
    w("seiza/index.html", shell("12星座 早見表｜なんさい？早見表", "生年月日からわかる星座の早見表。", body, "seiza/"))


def write_static():
    w("about.html", shell("運営者情報｜なんさい？早見表", "運営者情報。", f"""
<h1>運営者情報</h1>
<p>サイト名: {SITE}</p>
<p>このサイトは、生年月日から年齢・学年・干支・星座を計算する無料の早見表サービスです。</p>
<p>お問い合わせ: メール（運営者まで）</p>
<p>当サイトの情報は一般的な計算に基づくもので、正確性を保証するものではありません。学校の年度などは自治体・学校の制度をご確認ください。</p>
""", "about.html"))
    w("privacy.html", shell("プライバシーポリシー｜なんさい？早見表", "プライバシーポリシー。", """
<h1>プライバシーポリシー</h1>
<p>当サイトは、閲覧者の個人情報を取得しません。ページは静的HTMLであり、入力した生年月日はブラウザ内で計算されるだけで送信されません。</p>
<p>当サイトは、広告配信のため第三者（Google AdSense等）のCookieを使用する場合があります。その場合、Googleなどの第三者がCookieを使用して、当サイトや他サイトへのアクセス情報に基づいて広告を配信することがあります。</p>
<p>Cookieを無効にする方法やパーソナライズ広告の無効化については、Googleの「広告設定」等をご確認ください。</p>
<p>本ポリシーの内容は、必要に応じて変更することがあります。</p>
""", "privacy.html"))


def write_sitemap(urls):
    items = "".join(f"<url><loc>{BASE}/{u}</loc></url>" for u in urls)
    w("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>\n')
    w("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")


def main():
    if OUT.exists():
        import shutil
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    urls = ["", "gakunen/", "eto/", "seiza/", "about.html", "privacy.html"]
    write_index(urls)
    for y in range(YEAR_MIN, YEAR_MAX + 1):
        write_year_page(y)
        urls.append(f"born/{y}/")
        for m in range(1, 13):
            write_month_page(y, m)
            urls.append(f"born/{y}/{m:02d}/")
    write_gakunen()
    for e in range(2000, 2036):
        urls.append(f"gakunen/{e}/")
    write_eto()
    write_seiza()
    write_static()
    write_sitemap(urls)
    print("pages:", len(urls))


if __name__ == "__main__":
    main()
