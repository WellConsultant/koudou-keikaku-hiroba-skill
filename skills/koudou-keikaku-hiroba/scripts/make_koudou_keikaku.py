# 一般事業主行動計画（次世代育成支援対策推進法）を、入力シート（JSON）から作る。
# 出力：①行動計画のWord（会社に渡す物）②両立支援のひろば入力用の本文txt（入力欄にそのまま貼る物）
# 使い方：python3 -I make_koudou_keikaku.py <入力シート.json> <出力フォルダ>
#         python3 -I make_koudou_keikaku.py --template <出力フォルダ>   （空欄{{ }}のテンプレートを作る）
# 法令の数字は、最新の公式資料で確かめてから使う。
import json, os, re, sys
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH

INTRO = ("従業員が仕事と子育てを両立させることができ、従業員全員が働きやすい環境をつくることによって、"
         "全ての従業員がその能力を十分に発揮できるようにするため、次のように行動計画を策定する。")

TEMPLATE = {
    "会社名": "{{会社名（例：株式会社〇〇）}}",
    "代表者役職": "{{代表者の役職（例：代表取締役）}}",
    "代表者氏名": "{{代表者の氏名}}",
    "作成日": "{{令和　年　月　日}}",
    "計画期間": {"開始": "{{令和　年　月　日}}", "終了": "{{令和　年　月　日}}", "年数": "{{3}}"},
    "目標": [
        {"目標": "{{目標1：数値目標を1つ書く。例）計画期間中に、子が生まれた男性従業員の育児休業等の取得率を30％以上、出産した女性従業員の育児休業の取得率を100％とする。}}",
         "対策": [{"時期": "{{令和　年　月}}", "内容": "{{実施すること。例）育児休業などの制度を一覧にまとめ、従業員に配布する。}}"},
                  {"時期": "{{令和　年　月}}", "内容": "{{実施すること}}"}]},
        {"目標": "{{目標2：数値目標を1つ書く。例）計画期間中、フルタイム従業員1人あたりの各月の時間外労働と休日労働の合計時間を、月10時間未満とする。}}",
         "対策": [{"時期": "{{令和　年　月}}", "内容": "{{実施すること}}"}]},
        {"目標": "{{目標3：数値目標を1つ書く。例）従業員1人あたりの年次有給休暇の取得日数を、計画期間中に毎年度、年7日以上とする。}}",
         "対策": [{"時期": "{{令和　年　月}}", "内容": "{{実施すること}}"}]},
    ],
}


def build_text_lines(d):
    """行動計画の本文（見出し・目標・対策）を、(種類, 文) の並びで返す。"""
    p = d["計画期間"]
    lines = [("title", f"{d['会社名']}　行動計画"), ("p", INTRO),
             ("h", "1．計画期間"),
             ("p", f"{p['開始']}　～　{p['終了']}までの{p['年数']}年間"),
             ("h", "2．内容")]
    for g in d["目標"]:
        lines.append(("g", g["目標"]))
        lines.append(("p", "＜対策＞"))
        for t in g["対策"]:
            lines.append(("p", f"●{t['時期']}～　{t['内容']}"))
    lines += [("sign", d["作成日"]), ("sign", d["会社名"]), ("sign", f"{d['代表者役職']}　{d['代表者氏名']}")]
    return lines


def check(d):
    """作る前の検査。問題の一覧を返す（空なら通る）。"""
    errs = []
    raw = json.dumps(d, ensure_ascii=False)
    if "{{" in raw:
        errs.append("入力シートに {{ }} が残っています（空欄が埋まっていません）")
    if not d.get("目標"):
        errs.append("目標が1つもありません")
    for i, g in enumerate(d.get("目標", []), 1):
        if not re.search(r"[0-9０-９]", g.get("目標", "")):
            errs.append(f"目標{i}に数値がありません（数値目標を入れる）【要一次確認：公式の記載例】")
        if not g.get("対策"):
            errs.append(f"目標{i}に対策がありません")
        for t in g.get("対策", []):
            if not t.get("時期") or not t.get("内容"):
                errs.append(f"目標{i}の対策に、時期か内容の空欄があります")
    try:
        n = int(re.sub(r"\D", "", str(d["計画期間"]["年数"])) or 0)
        if not (2 <= n <= 5):
            errs.append("計画期間は2〜5年が目安です【要一次確認：厚生労働省の手引き】")
    except Exception:
        errs.append("計画期間の年数が読めません")
    return errs


def write_docx(d, path):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "游明朝"
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "游明朝")
    st.font.size = Pt(10.5)
    for kind, text in build_text_lines(d):
        para = doc.add_paragraph()
        run = para.add_run(text)
        if kind == "title":
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run.bold = True
            run.font.size = Pt(14)
        elif kind in ("h", "g"):
            run.bold = True
        elif kind == "sign":
            para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    doc.save(path)


def write_hiroba_txt(d, path):
    """ひろばの「計画の内容」欄に貼る本文（タイトルと署名を除く）。"""
    body = [t for k, t in build_text_lines(d) if k not in ("title", "sign")]
    open(path, "w", encoding="utf-8").write("\n".join(body) + "\n")


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--template":
        out = sys.argv[2]
        os.makedirs(out, exist_ok=True)
        write_docx(TEMPLATE, os.path.join(out, "一般事業主行動計画_テンプレート.docx"))
        open(os.path.join(out, "入力シート_空.json"), "w", encoding="utf-8").write(json.dumps(TEMPLATE, ensure_ascii=False, indent=2))
        print("テンプレートを作りました：", out)
        return
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    errs = check(d)
    if errs:
        print("作れません。次を直してください：")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    name = re.sub(r"[\\/:*?\"<>|]", "", d["会社名"])
    write_docx(d, os.path.join(out, f"一般事業主行動計画_{name}.docx"))
    write_hiroba_txt(d, os.path.join(out, f"両立支援のひろば入力用_行動計画本文_{name}.txt"))
    print("作りました：", out)


if __name__ == "__main__":
    main()
