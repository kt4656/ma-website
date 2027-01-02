import re
import json, os
SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('SITE_ROOT') or os.path.dirname(SRC)
BASE = 'https://shacho-hidariude.com'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500&family=Noto+Serif+JP:wght@600&display=swap" rel="stylesheet">'

ORG = {
    "@type": "ProfessionalService", "@id": BASE + "/#org",
    "name": "社長の左腕", "legalName": "タカダコンサルティング株式会社",
    "url": BASE + "/", "image": BASE + "/ogp.jpg", "logo": BASE + "/favicon.png",
    "description": "会社の譲渡・事業承継を検討する中小企業の経営者のための顧問サービス。企業価値の簡易算定、進め方の整理、提案や条件のセカンドオピニオン、交渉・デューデリジェンスの準備を支援します。",
    "areaServed": {"@type": "Country", "name": "日本"}, "foundingDate": "2026-02-05",
    "founder": {"@type": "Person", "@id": BASE + "/#rep", "name": "髙田 健史", "jobTitle": "代表取締役", "url": BASE + "/#about",
                "description": "キーエンスの営業を経て、M&A仲介会社で副部長を務め、100件以上の案件に関与。50億円超の案件やファンドへの譲渡も担当し、1,000人以上の経営者と向き合ってきた。2026年にタカダコンサルティング株式会社を設立。"},
    "knowsAbout": ["M&A", "事業承継", "会社売却", "企業価値評価", "デューデリジェンス", "M&Aセカンドオピニオン"],
}

def head(title, desc, path, extra_ld=None, og_type='website'):
    ld = {"@context": "https://schema.org", "@graph": [ORG, {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "社長の左腕", "inLanguage": "ja", "publisher": {"@id": BASE + "/#org"}}] + (extra_ld or [])}
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="社長の左腕">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/ogp.jpg">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1e3a5c">
<link rel="icon" href="/favicon.png" type="image/png" sizes="192x192">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/favicon.png">
{FONTS}
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="head"><div class="wrap">
<a class="logo" href="/">社長の左腕</a>
<nav class="nav" aria-label="メニュー"><a href="/#service">できること</a><a href="/#price">料金</a><a href="/#about">代表・会社概要</a><a href="/column/">コラム</a><a class="btn" href="/#contact">無料相談</a></nav>
</div></header>
<main>
'''

FOOT = '''</main>
<a class="sticky-cta" href="/#contact">無料で相談する（30分）</a>
<footer><div class="wrap">
<div>社長の左腕<br>運営：タカダコンサルティング株式会社</div>
<div><a href="/">トップ</a>　<a href="/column/">コラム</a>　<a href="/#contact">お問い合わせ</a>　<a href="/privacy/">個人情報の取り扱い</a><br>&copy; 2026 タカダコンサルティング株式会社</div>
</div></footer>
</body>
</html>
'''

def write(path, html):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if path.endswith('.html'):
        import re as _re
        parts = _re.split(r'(<script.*?</script>)', html, flags=_re.S)
        html = ''.join(x if x.startswith('<script') else _re.sub(r'&(?!amp;|lt;|gt;|quot;|copy;|#)', '&amp;', x) for x in parts)
    open(p, 'w', encoding='utf-8').write(html)

FAQ = [
 ("まだ売ると決めていません。相談してもよいですか。", "はい。売る・続ける・親族や社員に引き継ぐ、のどれが合うかを整理するところからお手伝いします。結果として「今は売らない」という結論になることもあります。"),
 ("M&A仲介会社やFAにすでに依頼しています。それでも利用できますか。", "利用できます。提示された条件や進め方について、第三者の立場から意見をお伝えします（セカンドオピニオン）。依頼先との契約内容によっては情報の共有に制限があるため、最初に契約書を一緒に確認します。"),
 ("どのくらいの規模・業種の会社が対象ですか。", "売上1億円〜50億円ほどの中小企業からのご相談が中心です。業種の制限はありません。製造業、建設業、介護・福祉は特に多く関わってきた分野です。"),
 ("相談すると、売却を勧められたり営業を受けたりしませんか。", "いたしません。無料相談のあと、こちらから繰り返しご連絡することはありません。お話を伺った結果、「いまは動かないほうがよい」とお伝えすることもあります。"),
 ("料金はいくらですか。", "初回のご相談（30分）は無料です。顧問契約の費用は、会社の規模とご相談の内容によって変わるため、お話を伺ったうえで書面でお見積りします。お見積りを見てから、ご依頼するかどうかを決めていただけます。"),
 ("顧問料には何が含まれますか。", "企業価値の簡易算定、承継の選択肢の整理、買い手候補の検討、条件交渉とデューデリジェンスの準備、依頼先の選び方の相談までを含みます。税務申告や契約書の作成など、士業の独占業務は含みません。必要な場合は専門家をご紹介します。"),
 ("相談の方法と対応エリアを教えてください。", "オンライン（Zoom等）・電話・メールで全国対応しています。首都圏は対面でも伺います。初回の30分は無料です。"),
 ("相談した内容が外に漏れることはありませんか。", "ご相談内容は厳重に管理し、ご本人の同意なく第三者に伝えることはありません。必要に応じて、初回のご相談前に秘密保持契約を結びます。"),
 ("契約期間の途中でやめることはできますか。", "顧問契約は半年単位です。更新は任意で、自動更新ではありません。期間中の扱いは契約前に書面でご説明します。"),
]
faq_html = '\n'.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
faq_ld = {"@type": "FAQPage", "@id": BASE + "/#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

POSTS = [
 ("taxi-bus-baikyaku", "タクシー・バス会社の譲渡は、国の認可を待つ数か月で差がつく。段取りと5つの確認点", "タクシー・貸切バスの売却・事業譲渡。道路運送法の認可が必要な場合、審査の日数、一部を譲るときの扱い、更新制、運転者や車庫など、買い手が見る5つの点を整理します。", "2027-02-05"),
 ("jinzai-haken-baikyaku", "人材派遣・紹介の許可は、渡せない。それでも事業を止めずに譲るための順番", "人材派遣・人材紹介会社の売却・事業譲渡。許可の扱い、空白を作らない事前の申請、資産の条件、2025年からの紹介業の新しい決まりなど、買い手が見る5つの点を整理します。", "2027-02-03"),
 ("soko-baikyaku", "倉庫会社の譲渡で見られるのは、登録より建物。買い手が確かめる5つのこと", "倉庫業の売却・事業譲渡。登録は30日以内の届出で引き継げ、一部の譲渡にも使えます。検査済証や用途、借りている倉庫、荷主との契約など、買い手が見る点を整理します。", "2027-02-01"),
 ("ryokan-baikyaku", "旅館を譲る日は、必ず「承認のあと」に。許可・温泉・予約の引き継ぎ方", "旅館・ホテルの売却・事業譲渡。2023年12月から、譲る前に承認を受ければ旅館業の許可を引き継げます。温泉や食堂の手続き、建物、予約など、買い手が見る点を整理します。", "2027-01-29"),
 ("denki-setsubi-baikyaku", "電気・設備工事の許可は、引き継ぎ方が3通り。「前もって」「30日以内」「取り直し」", "電気工事・設備工事会社の売却・事業譲渡。建設業許可の認可、電気工事業の登録の承継、水道の指定の取り直しの違いと日程、買い手が見る5つの点を整理します。", "2027-01-27"),
 ("esthe-baikyaku", "エステサロンの譲渡は、「まだ施術していない分」がいくらあるかで決まる", "エステ・脱毛サロンの売却・事業譲渡。前受金の計算方法、お客様との契約の引き継ぎ、特定商取引法の書面、施術に必要な資格など、買い手が見る5つの点を整理します。", "2027-01-25"),
 ("petshop-baikyaku", "ペットショップの登録は、譲れない。お店を休まずに引き継ぐための順番", "ペットショップ・トリミング・ペットホテルの売却。第一種動物取扱業の登録は引き継げないため、譲り方と日程が重要です。頭数の基準や責任者など、買い手が見る点を整理します。", "2027-01-22"),
 ("lpgas-baikyaku", "LPガスの登録を引き継げるのは、「全部」を譲るときだけ。販売店の社長が先に整理すること", "LPガス販売店の売却・事業譲渡。液化石油ガス法の承継の条件、2025年4月からの三部料金制の影響、設備の貸与や保安の記録など、買い手が見る5つの点を整理します。", "2027-01-20"),
 ("cleaning-baikyaku", "クリーニング店を譲るなら、廃止届を先に出さない。引き継ぎの順番と5つの確認点", "クリーニング店の売却・事業譲渡。2023年12月から届出で営業を引き継げます。廃止届を先に出したときの注意、溶剤と用途地域、土壌など、買い手が見る点を整理します。", "2027-01-18"),
 ("biyoshitsu-baikyaku", "美容室は、届出で引き継げるようになった。譲渡を左右するスタッフ・回数券・貸主の話", "美容室の事業譲渡・売却。2023年12月から美容所は届出で引き継げます。手続きの変更点、回数券やコースの残り、業務委託、貸主の承諾、管理美容師など、買い手が見る5つの点を整理します。", "2027-01-15"),
 ("kaitai-kaisha-tegami", "「御社に関心のある会社があります」と手紙が届いたら。返事の前に決めておくこと", "M&Aの手紙や電話が届いたときの考え方。差出人の種類、返事の前に決めておく3つのこと、最初の面談で聞くこと、資料を渡す順番、断り方の文例をまとめました。", "2027-01-13"),
 ("shinzoku-jugyoin-daisansha", "子どもが継がないなら、売るしかないのか。親族・従業員・第三者への承継を比べる", "親族内承継、従業員承継、第三者への譲渡（M&A）を、資金・手取り・個人保証・準備期間で比較。2028年から始まる事業承継税制の新しい特例措置（令和9年度大綱）も整理します。", "2027-01-11"),
 ("jigyo-shokei-ma-hojokin", "M&Aの補助金は、契約のあとでは間に合わない。売り手が使える枠と4つの注意", "事業承継・M&A補助金（16次公募）の売り手向けの枠、補助率と上限額、交付決定前の契約は対象外になる点などの注意、無料で使える公的な相談窓口をまとめました。", "2027-01-08"),
 ("sanpai-kaisha-baikyaku", "産廃の許可は、事業譲渡では引き継げない。会社を譲る前に知っておきたい許可と施設の扱い", "産廃処理会社の売却・事業承継。処理業の許可は事業譲渡では引き継げず、施設の設置許可は知事の許可で承継できます。買い手が確認する5項目と準備を整理します。", "2027-01-06"),
 ("kaite-sagashikata", "いちばん高い買い手が、いちばん良い相手とは限らない。買い手の4種類と探し方", "会社売却の買い手（同業・異業種・ファンド・個人）の特徴と、仲介会社、金融機関、事業承継・引継ぎ支援センター、マッチングサイトなどの探し方、候補の比べ方を整理します。", "2027-01-04"),
 ("keibi-kaisha-baikyaku", "警備会社の売却は、なぜ株式譲渡が選ばれるのか。認定と買い手が見る5つの点", "警備会社の売却・事業承継。警備業の認定は事業譲渡では引き継げないため株式譲渡が一般的です。警備員、教育の記録、労務、単価など買い手が見る点を整理します。", "2027-01-01"),
 ("hyomei-hosho-hosho", "売ったあとに代金を返すことになる条項。表明保証と補償で売り手が交渉する4つの点", "M&Aの最終契約の表明保証と補償を、売り手の立場で解説。補償の上限・期間・下限・範囲の決め方、「知る限り」の限定、開示による例外の作り方を整理します。", "2026-12-30"),
 ("jidosha-seibi-baikyaku", "整備工場の認証は、事業譲渡でも引き継げる。買い手が見る5つの点", "自動車整備工場の売却・事業承継。認証は事業譲渡でも引き継げます（道路運送車両法第83条）。指定工場の扱い、整備士・検査員、顧客台帳など買い手が見る点を整理します。", "2026-12-28"),
 ("baishu-kansa-junbi", "買収監査で価格が下がる会社、下がらない会社。売り手が聞かれることと備え", "買収監査（DD）で確認される内容を、財務・税務・法務・労務・事業・不動産の分野別に整理。未払い残業代や株式の経緯などつまずきやすい点と、事前にそろえる資料の一覧つき。", "2026-12-25"),
 ("fudosan-kanri-baikyaku", "不動産管理会社の価値は、管理戸数の「中身」で決まる。譲渡の前に確かめること", "賃貸管理・不動産会社の売却・事業承継。宅建業の免許と賃貸住宅管理業の登録の扱い、管理契約とオーナーの同意、預り金など、買い手が確認する5項目を整理します。", "2026-12-23"),
 ("kihon-goi-ikohyomei", "基本合意書に署名すると、何が決まり、何がまだ動くのか。意向表明書との違い", "M&Aの意向表明書と基本合意書の役割、法的拘束力のある条項（独占交渉・秘密保持）、基本合意の前に確かめる点、合意後に価格が下がる理由を、売り手の立場で整理します。", "2026-12-22"),
 ("kaisha-baikyaku-zeikin", "3億円で会社を売ると、手取りはいくらか。税金の仕組みと計算例", "会社を3億円で譲渡した場合、手取りは約2億2,900万円（記事内の計算例）。会社売却の税金を、株式譲渡（20.315％）・事業譲渡・役員退職金に分けて整理し、2027年分から強化される高額な譲渡益への課税も解説します。", "2026-12-18"),
 ("keieisha-hosho-kaijo", "会社を売っても、個人保証は自動では外れない。解除までの流れと契約の要点", "会社を売却しても、経営者保証（個人保証）は自動では外れません。金融機関の同意が必要です。解除までの流れ、最終契約に入れておきたい3つの条項、2024年以降の業界ルール（実行から60営業日以内などの目安）を整理します。", "2026-12-18"),
 ("kabushiki-joto-jigyo-joto", "株式譲渡と事業譲渡、どちらで売るべきか。業種別・許認可の早見表つき", "株式譲渡と事業譲渡の違いを、契約・従業員・許認可・債務・税金で比較。建設、運送、飲食、薬局、介護、障害福祉、派遣の許認可が引き継げるかを一覧にしました。", "2026-12-18"),
 ("akaji-kaisha-baikyaku", "赤字の会社売却はできるのか。買い手が見る赤字の理由と廃業との比べ方", "赤字・債務超過でも会社売却が成り立つ場合と難しい場合の違い、買い手が見る赤字の理由、廃業と比べたときの費用を、休廃業の統計とあわせて整理します。", "2026-12-18"),
 ("jugyoin-torihikisaki-tsutaekata", "会社を売ることを、社員にいつ、どう切り出すか。伝える順番と内容", "M&Aを従業員・取引先・金融機関に伝える一般的な時期と順番、最初の説明で答えるべき内容、取引先の契約で確認する条項（チェンジ・オブ・コントロール）をまとめました。", "2026-12-18"),
 ("chozai-yakkyoku-baikyaku", "調剤薬局は、譲ると点数が下がるのか。2026年度改定後に確かめる5つのこと", "調剤薬局の売却・事業譲渡で買い手が見る点、開設許可と保険薬局の指定の扱い、2026年度改定で新設された門前薬局等立地依存減算と譲渡の関係を整理します。", "2026-12-18"),
 ("shogai-fukushi-baikyaku", "障害福祉の事業譲渡で、報酬が下がる場合と下がらない場合。2026年6月からの新ルール", "放課後等デイサービス、就労継続支援B型、グループホーム、訪問看護の売却・事業譲渡。2026年6月からの新規指定の減額と、事業譲渡で対象外になる手続きを解説します。", "2026-12-18"),
 ("unso-kaisha-baikyaku", "運送会社の売却で、いちばん金額が動くのは残業代。買い手が見る5つの点", "運送会社の売却・事業承継で買い手が見る点、株式譲渡と事業譲渡での許可の扱い、トラック新法（許可更新制・適正原価）の施行状況を、2026年12月時点で整理します。", "2026-12-18"),
 ("it-ses-kaisha-baikyaku", "SES・開発会社の価格は、人数より定着で決まる。買い手が見る5つの点", "SES・システム開発会社の売却で買い手が見るのは、エンジニアの定着、取引先の集中と商流、契約と働き方の実態、外注先との取引、労務の5つです。労働者派遣の許可の扱いと、譲渡の前にできる準備もまとめました。", "2026-12-18"),
 ("inshokuten-baikyaku", "飲食店の営業許可は、取り直さずに引き継げる。譲渡で本当に詰まるのは貸主の承諾", "飲食店の売却・事業譲渡。2023年12月から営業許可は届出で引き継げるようになりました。その条件と、貸主の承諾、造作、買い手が確認する5項目を整理します。", "2026-12-18"),
 ("kaisha-baikyaku-nagare", "会社売却は何から始まり、いつ終わるのか。9段階の流れと期間", "会社売却は、相談を始めてから成約まで一般に半年から1年かかります。準備、相手探しと交渉、調査と契約の9段階ごとに、期間の目安と社長がすることを表で説明。事業譲渡で進める場合の期間と手続きも整理しました。", "2026-12-14"),
 ("seizogyo-kaisha-baikyaku", "製造業の会社を売る前に。買い手が工場で必ず確かめる5つのこと", "製造業の会社売却で買い手が確かめるのは、取引先の集中、技術の引き継ぎ、設備、原価と在庫、品質と労務の5つです。工場の土地・建物の扱い、土壌の問題、相談の前に整理しておく資料もまとめました。", "2026-12-14"),
 ("kaigo-jigyosho-baikyaku", "介護事業所を譲る前に。指定・人員・報酬で買い手が見る5つのこと", "デイサービスや訪問介護の事業譲渡・売却。廃止届と新しい指定の締め切りから逆算した日程、株式譲渡との違い、買い手が見る5つの点を、経営者向けにまとめました。", "2026-12-14"),
 ("kensetsu-kaisha-baikyaku", "建設会社を売る前に知っておきたい、買い手が必ず見る5つの点", "建設会社の売却・事業譲渡。建設業許可を引き継ぐ事前の認可（90日前の申請など）と一部業種だけでは使えない点、買い手が見る5つの点を、経営者向けにまとめました。", "2026-12-14"),
 ("kaisha-baikyaku-kakaku", "うちの会社はいくらで売れるのか。価格が決まる仕組みを数字で解説", "中小企業の会社売却の価格は「時価の純資産＋実態の営業利益の数年分」が出発点です。純資産8,000万円・利益2,000万円の計算例で目安の出し方を示し、決算書の利益との違い、価格が上下する要因、手取りの考え方を説明します。", "2026-12-14"),
 ("second-opinion", "その条件で返事をして大丈夫か。M&Aのセカンドオピニオンで確かめられる5つのこと", "M&Aのセカンドオピニオンは、進行中の会社売却について依頼先とは別の専門家に意見を聞くことです。確かめられる5つのこと（価格・手数料・相手先・契約の条件・進め方）、効果が大きい3つの時期、専任契約や秘密保持との関係を整理します。", "2026-12-14"),
 ("baikyaku-junbi", "会社を売ろうか迷ったら、誰かに相談する前に整理したい5つのこと", "会社の売却を迷い始めたら、譲る理由と時期、譲ったあとの希望、譲れない条件、数字と資料、社長個人と会社の線引きの5つを先に整理します。そのまま使える1枚の書き出しシートつきです。", "2026-12-14"),
 ("keiyaku-kakunin", "同じ5％でも報酬は大きく変わる。M&A支援会社と契約する前に確かめること", "M&A仲介会社・FAと契約する前に確かめる点をまとめました。同じ5％でも、報酬の基準が株式の価額か負債を含めた総資産かで金額は変わります。専任条項、中途解約、テール条項は、国のガイドラインの目安とあわせて整理します。", "2026-12-14"),
]

CATS = [('gyoshu', '業種別に読む'), ('kihon', '価格と進め方の基本'), ('irai', '依頼先の選び方・セカンドオピニオン')]
CATNAME = dict(CATS)
CATSHORT = {'gyoshu': '業種別', 'kihon': '価格と進め方の基本', 'irai': '依頼先の選び方'}
def cat_nav():
    return '<nav class="cats" aria-label="カテゴリ">' + ''.join(f'<a href="/column/#{c}">{CATSHORT[c]}<span>{sum(1 for x in POSTS if CAT[x[0]]==c)}本</span></a>' for c, _ in CATS) + '</nav>'
import datetime as _dt
TODAY = os.environ.get('BUILD_DATE') or (_dt.datetime.utcnow() + _dt.timedelta(hours=9)).strftime('%Y-%m-%d')
ALL_POSTS = POSTS
POSTS = [p for p in ALL_POSTS if p[3] <= TODAY]
CAT = {'taxi-bus-baikyaku': 'gyoshu', 'jinzai-haken-baikyaku': 'gyoshu', 'soko-baikyaku': 'gyoshu', 'ryokan-baikyaku': 'gyoshu', 'denki-setsubi-baikyaku': 'gyoshu', 'esthe-baikyaku': 'gyoshu', 'petshop-baikyaku': 'gyoshu', 'lpgas-baikyaku': 'gyoshu', 'cleaning-baikyaku': 'gyoshu', 'biyoshitsu-baikyaku': 'gyoshu', 'kaitai-kaisha-tegami': 'kihon', 'kensetsu-kaisha-baikyaku': 'gyoshu', 'seizogyo-kaisha-baikyaku': 'gyoshu', 'kaigo-jigyosho-baikyaku': 'gyoshu',
       'kaisha-baikyaku-kakaku': 'kihon', 'kaisha-baikyaku-nagare': 'kihon', 'baikyaku-junbi': 'kihon',
       'second-opinion': 'irai', 'keiyaku-kakunin': 'irai',
       'unso-kaisha-baikyaku': 'gyoshu', 'chozai-yakkyoku-baikyaku': 'gyoshu', 'it-ses-kaisha-baikyaku': 'gyoshu', 'inshokuten-baikyaku': 'gyoshu', 'shogai-fukushi-baikyaku': 'gyoshu',
       'kaisha-baikyaku-zeikin': 'kihon', 'keieisha-hosho-kaijo': 'kihon', 'kabushiki-joto-jigyo-joto': 'kihon', 'akaji-kaisha-baikyaku': 'kihon', 'jugyoin-torihikisaki-tsutaekata': 'kihon',
       'clinic-iryohojin-shokei': 'gyoshu', 'fudosan-kanri-baikyaku': 'gyoshu', 'jidosha-seibi-baikyaku': 'gyoshu', 'keibi-kaisha-baikyaku': 'gyoshu', 'sanpai-kaisha-baikyaku': 'gyoshu',
       'kihon-goi-ikohyomei': 'kihon', 'baishu-kansa-junbi': 'kihon', 'hyomei-hosho-hosho': 'kihon', 'kaite-sagashikata': 'kihon', 'jigyo-shokei-ma-hojokin': 'kihon', 'shinzoku-jugyoin-daisansha': 'kihon'}

BASICS = [('kaisha-baikyaku-nagare', '会社売却の流れと期間'), ('kaisha-baikyaku-kakaku', '会社売却の価格の決まり方'), ('kaisha-baikyaku-zeikin', '会社売却の税金と手取り'),
          ('kabushiki-joto-jigyo-joto', '株式譲渡と事業譲渡の違い'), ('akaji-kaisha-baikyaku', '赤字の会社売却'), ('keiyaku-kakunin', 'M&amp;A仲介会社・FAとの契約前の確認')]
index = head("社長の左腕｜会社売却・事業承継の相談とM&Aセカンドオピニオン",
             "会社の売却・事業承継を考える中小企業の社長（売り手）のための相談窓口です。価格の目安、進め方の整理、受けている提案や条件のセカンドオピニオンまで、M&A仲介会社の元副部長が直接担当します。初回30分無料・全国オンライン対応。運営はタカダコンサルティング株式会社。",
             "/", [faq_ld]) + f'''
<div class="hero">
<div class="hero-text">
<h1>会社の譲渡と事業承継を、<br>社長の隣で考えます。</h1>
<p>「社長の左腕」は、会社を譲るかどうか迷っている段階から、条件の交渉、契約の直前まで、社長の側に立って相談に乗る顧問サービスです。M&amp;A仲介会社で副部長を務めた代表が、すべてのご相談を直接担当します。</p>
<a class="btn" href="#contact">無料で相談する（30分）</a>
<p class="hero-note">資料の準備は不要です。売ると決めていない段階でも構いません。<br>ご相談の事実も内容も、外に出ることはありません。</p>
</div>
<div class="hero-img"><img src="/assets/hero-1600.jpg" srcset="/assets/hero-800.jpg 800w, /assets/hero-1600.jpg 1600w" sizes="(max-width:820px) 100vw, 52vw" width="1600" height="1067" alt="打ち合わせでノートにメモを取る様子" fetchpriority="high"></div>
</div>

<div class="proof"><div class="wrap">
<div><b>100<small>件以上</small></b><span>M&amp;A案件への関与</span></div>
<div><b>1,000<small>人以上</small></b><span>向き合ってきた経営者</span></div>
<div><b>50<small>億円超</small></b><span>の案件、ファンドへの譲渡も経験</span></div>
<div><b>1〜50<small>億円</small></b><span>主なご相談先の売上規模</span></div>
</div></div>

<section id="when"><div class="wrap">
<h2 class="sec-title">こんなときに、ご相談ください</h2>
<p class="lead">会社の譲渡は、多くの社長にとって一度きりの経験です。判断の材料が足りないと感じたときに、気軽に聞ける相手としてお使いください。</p>
<div class="cols">
<div><h3>売るかどうか、まだ決めていない</h3><p>後継者がいない、体力的にきつくなってきた。けれど売ると決めたわけではない。そういう段階で、選択肢と会社のおおよその価値を整理します。</p></div>
<div><h3>提案を受けたが、判断がつかない</h3><p>譲渡価格や手数料、相手先について提案を受けたものの、妥当かどうかがわからない。第三者として内容を確認し、意見をお伝えします。</p></div>
<div><h3>交渉や調査の進め方に不安がある</h3><p>買い手との条件交渉、買収監査（デューデリジェンス）への対応、契約書の確認ポイントなど、次に何が起きるかを先回りして準備します。</p></div>
</div>
</div></section>

<section id="insight" class="paper"><div class="wrap">
<h2 class="sec-title">100件を超える案件から、お伝えできること</h2>
<p class="lead">教科書には載りにくい、けれど結果を左右することがあります。ご相談では、こうした点をご自身の会社に当てはめてお話しします。</p>
<div class="notes">
<div><h3>価格は「決算書の利益」ではなく「実態の利益」で決まります</h3><p>役員報酬、節税のための保険や経費、社長個人に関わる支出。これらを整理し直すと、会社の見え方は大きく変わります。決算書だけを見て「うちは値段がつかない」と思い込んでいる社長は少なくありません。</p></div>
<div><h3>買い手が最後まで気にするのは、「社長が抜けても回るか」です</h3><p>主要な取引先や技術、許認可、現場のまとめ役が社長ひとりに集まっている会社ほど、条件は厳しくなります。引き継ぎの筋道を先に示せるかどうかで、価格も交渉の流れも変わります。</p></div>
<div><h3>話が壊れるのは、調査の途中で「初めて出てくる話」があるときです</h3><p>未払いの残業代、帳簿に載っていない約束、許認可や契約の不備。隠すつもりがなくても、あとから出ると信頼を失います。先に洗い出して自分から伝えたほうが、結果として条件を守れます。</p></div>
<div><h3>相手が1社だけだと、条件が良いのか悪いのか判断できません</h3><p>比べる対象があって初めて、価格や条件の妥当性がわかります。すでに1社と話が進んでいる場合でも、判断の物差しをお渡しできます。</p></div>
</div>
</div></section>

<section id="service"><div class="wrap split">
<div>
<h2 class="sec-title">できること</h2>
<ul class="list">
<li><b>企業価値の簡易算定</b><span>決算書をもとに、譲渡価格のおおよその目安をお伝えします。</span></li>
<li><b>承継の選択肢の整理</b><span>親族・社員への承継、第三者への譲渡、継続。それぞれの現実的な見通しを比べます。</span></li>
<li><b>M&amp;Aのセカンドオピニオン</b><span>受けている提案や条件について、第三者の立場から意見をお伝えします。</span></li>
<li><b>条件交渉・デューデリジェンスの準備</b><span>聞かれること、求められる資料、譲れない条件の決め方を事前に整えます。</span></li>
<li><b>譲渡の実行支援</b><span>ご希望があれば、相手探しから条件交渉、成約までを引き続きお手伝いします。</span></li>
<li><b>依頼先の選び方の相談</b><span>M&amp;A仲介会社やFAに依頼する場合の、契約内容の見方や比べ方をご説明します。</span></li>
</ul>
</div>
<img src="/assets/desk-1600.jpg" srcset="/assets/desk-800.jpg 800w, /assets/desk-1600.jpg 1600w" sizes="(max-width:820px) 100vw, 480px" width="1600" height="1067" loading="lazy" alt="机の上のノートとペン、コーヒー">
</div></section>

<section id="industry" class="paper"><div class="wrap">
<h2 class="sec-title">業種ごとに、見られるところが違います</h2>
<p class="lead">代表が特に多く関わってきた3つの業種について、買い手がまず確認する点を挙げます。ほかの業種のご相談もお受けしています。</p>
<div class="cols">
<div><h3>製造業</h3><p>特定の取引先への依存度、設備の更新時期、技術を持つ社員の年齢構成。図面や加工のノウハウが「人」にあるのか「仕組み」にあるのかが問われます。</p></div>
<div><h3>建設業</h3><p>建設業許可と経営事項審査の点数、有資格者の在籍、元請けとの関係。許可の要件を支えている人が社長自身の場合、引き継ぎ方が要になります。</p></div>
<div><h3>介護・福祉</h3><p>指定の引き継ぎ、人員基準を満たす体制、管理者や有資格者の定着、稼働率。行政への手続きと譲渡の時期を合わせる段取りが欠かせません。</p></div>
</div>
<p class="mid-cta"><a class="btn" href="#contact">自社の場合を相談する（無料・30分）</a></p>
</div></section>

<section id="flow"><div class="wrap">
<h2 class="sec-title">ご相談の流れ</h2>
<p class="lead">お問い合わせから2営業日以内に、代表の髙田が直接ご連絡します。</p>
<ol class="steps">
<li><b>無料相談（30分）</b><span>オンラインまたは電話で、いまの状況とお困りごとを伺います。資料の準備は要りません。</span></li>
<li><b>進め方のご提案</b><span>顧問としてお手伝いできる内容と期間、費用を書面でお伝えします。合わなければ、ここで終わりにして構いません。</span></li>
<li><b>顧問契約・支援開始</b><span>秘密保持契約を結んだうえで、決算書などを拝見し、具体的な整理に入ります。</span></li>
</ol>
</div></section>

<section id="price" class="paper"><div class="wrap narrow">
<h2 class="sec-title">料金</h2>
<table>
<tr><th>初回相談</th><td>無料（30分）</td></tr>
<tr><th>顧問契約</th><td>お問い合わせください<br><span class="small">会社の規模とご相談の内容を伺ったうえで、書面でお見積りします。半年ごとの契約で、自動更新はありません。</span></td></tr>
<tr><th>譲渡の実行支援</th><td>お問い合わせください<br><span class="small">相手探しから成約までをご依頼いただく場合の費用です。お支払い済みの顧問料は成功報酬から差し引きます。</span></td></tr>
</table>
<p class="small" style="margin-top:16px">無料相談の時点で費用はかかりません。お見積りを見てから、ご依頼するかどうかを決めていただけます。</p>
<p class="mid-cta" style="text-align:left;margin-top:28px"><a class="btn" href="#contact">料金を問い合わせる</a></p>
</div></section>

<section id="promise"><div class="wrap">
<h2 class="sec-title">ご相談にあたって、大切にしていること</h2>
<div class="cols four">
<div><h3>秘密を守ります</h3><p>ご相談の事実も内容も、同意なく外に出すことはありません。必要に応じて、最初に秘密保持契約を結びます。</p></div>
<div><h3>譲渡を前提にしません</h3><p>続ける、身内に引き継ぐ、という結論でも構いません。会社とご家族にとって納得できる形を一緒に探します。</p></div>
<div><h3>代表が最後まで担当します</h3><p>担当が途中で替わることはありません。初回のご相談から契約の直前まで、同じ人間がお応えします。</p></div>
<div><h3>専門外は専門家につなぎます</h3><p>税務や法務の判断が必要な場面では、税理士・弁護士などの専門家と連携して進めます。</p></div>
</div>
</div></section>

<section id="about" class="paper"><div class="wrap narrow">
<h2 class="sec-title">代表</h2>
<p class="rep-name">髙田 健史<span class="small">　たかだ けんじ</span></p>
<p class="small">タカダコンサルティング株式会社 代表取締役</p>
<p>キーエンスで営業を経験したあと、M&amp;A仲介会社に移り、副部長として製造業・建設業・介護福祉などの譲渡案件に関わってきました。関与した案件は100件を超え、50億円を超える案件や、ファンドへの譲渡も担当しました。これまでに向き合ってきた経営者は1,000人以上になります。</p>
<p>会社を譲る社長の多くは、M&amp;Aが初めてです。判断に必要なのは特別な知識よりも、「次に何が起きるか」を知っている人が隣にいることだと考え、このサービスを始めました。ご相談には、すべて私が直接お応えします。</p>
<ul class="history">
<li><span>キーエンス</span>営業職。全国の営業実績で上位入賞。</li>
<li><span>M&amp;A仲介会社</span>社内の歴代記録を更新し、新人賞を受賞。課長を経て副部長。チームを率いながら、複数業種の成約を担当。</li>
<li><span>2026年</span>タカダコンサルティング株式会社を設立。「社長の左腕」を開始。</li>
</ul>
<h2 class="sec-title" style="margin-top:72px">会社概要</h2>
<table>
<tr><th>会社名</th><td>タカダコンサルティング株式会社</td></tr>
<tr><th>サービス名</th><td>社長の左腕</td></tr>
<tr><th>代表者</th><td>髙田 健史</td></tr>
<tr><th>設立</th><td>2026年2月5日</td></tr>
<tr><th>事業内容</th><td>M&amp;Aアドバイザリー業務、M&amp;Aセカンドオピニオン、事業承継に関するコンサルティング、企業価値評価・デューデリジェンス支援</td></tr>
</table>
</div></section>

<section id="faq"><div class="wrap narrow">
<h2 class="sec-title">よくあるご質問</h2>
{faq_html}
</div></section>

<section id="column-list" class="paper"><div class="wrap narrow">
<h2 class="sec-title">コラム</h2>
<p class="lead" style="margin-bottom:24px">業種ごとの論点や、価格・手続きの基本をまとめています。</p>
<p class="cats-lead" style="margin-top:0">新しい記事</p>
<ul class="posts">
''' + '\n'.join(f'<li><a href="/column/{s}/"><b>{t}</b><span>{d}</span></a></li>' for s, t, d, _ in POSTS[:4]) + '''
</ul>
<p class="cats-lead">会社売却の基本の記事</p>
<ul class="basics">
''' + '\n'.join(f'<li><a href="/column/{s}/">{t}</a></li>' for s, t in BASICS) + '''
</ul>
<p class="cats-lead">カテゴリから探す</p>
''' + cat_nav() + '''
<p class="mid-cta" style="margin-top:24px"><a class="btn ghost" href="/column/">コラムをすべて見る（全''' + str(len(POSTS)) + '''本）</a></p>
</div></section>

<section id="contact"><div class="wrap narrow">
<h2 class="sec-title">無料相談・お問い合わせ</h2>
<p class="lead">下のフォームからご連絡ください。2営業日以内に、代表の髙田からお返事します。ご相談内容を外部に伝えることはありません。</p>
<ul class="assure"><li>資料の準備は要りません</li><li>無料相談のあと、こちらから営業のご連絡はしません</li><li>ご希望があれば、先に秘密保持契約を結びます</li></ul>
<form id="contactForm" action="https://formspree.io/f/xzdjaggy" method="POST">
<input type="hidden" name="_subject" value="【社長の左腕】無料相談のお申し込み">
<input type="hidden" name="直前に見ていた記事" id="f-from" value="">
<div><label for="f-type">ご相談の内容に近いもの</label><select id="f-type" name="ご相談の種類" required>
<option value="">選んでください</option>
<option>会社を譲ることを考えている</option>
<option>M&amp;Aの提案を受けている、または依頼中</option>
<option>親族や社員への引き継ぎを考えている</option>
<option>まだ何も決めていない</option>
<option value="営業・取材・提携のご連絡">営業・取材・提携のご連絡（ご相談以外）</option>
</select><p class="small type-note" id="typeNote" hidden>ご相談を優先しているため、営業・取材・提携のご連絡にはお返事できないことがあります。</p></div>
<div><label for="f-company">会社名<small>任意・あとからでも構いません</small></label><input id="f-company" name="会社名" type="text" autocomplete="organization"></div>
<div><label for="f-name">お名前</label><input id="f-name" name="お名前" type="text" required autocomplete="name"></div>
<div><label for="f-email">メールアドレス</label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
<div><label for="f-tel">電話番号<small>任意</small></label><input id="f-tel" name="電話番号" type="tel" autocomplete="tel"></div>
<div><label for="f-msg">ご相談内容<small>任意・ひとことで構いません</small></label><textarea id="f-msg" name="ご相談内容"></textarea></div>
<p class="small" style="margin:0">ご入力いただいた内容は、ご相談への対応のためだけに使います。詳しくは<a href="/privacy/">個人情報の取り扱い</a>をご覧ください。</p>
<div><button class="btn" type="submit">送信する</button></div>
<p class="form-msg" id="formMsg" role="status"></p>
</form>
</div></section>
<script>
{
const f=document.getElementById('contactForm'),m=document.getElementById('formMsg'),t=document.getElementById('f-type'),SALES='営業・取材・提携のご連絡';
try{const r=new URL(document.referrer);if(r.origin===location.origin&&r.pathname.startsWith('/column/'))document.getElementById('f-from').value=r.pathname;}catch(_){}
t.addEventListener('change',()=>{document.getElementById('typeNote').hidden=t.value!==SALES;});
f.addEventListener('submit',async e=>{
  e.preventDefault();
  f.elements._subject.value=t.value===SALES?'【社長の左腕】営業・取材・提携のご連絡':'【社長の左腕】ご相談：'+t.value;
  const b=f.querySelector('button');b.disabled=true;b.textContent='送信中…';
  try{
    const r=await fetch(f.action,{method:'POST',headers:{Accept:'application/json'},body:new FormData(f)});
    if(!r.ok)throw 0;
    const sales=t.value===SALES;f.reset();document.getElementById('typeNote').hidden=true;m.textContent=sales?'送信しました。':'送信しました。2営業日以内にご連絡します。';
  }catch(_){m.textContent='送信できませんでした。お手数ですが、時間をおいてもう一度お試しください。';}
  m.classList.add('show');b.disabled=false;b.textContent='送信する';
});
}
</script>
''' + FOOT
write('index.html', index)

CTA = '<div class="cta"><p>ご自身の会社の場合はどうか、30分の無料相談でお話を伺います。</p><a class="btn" href="/#contact">無料で相談する</a></div>'

BODY = {
"second-opinion": '''
<p>M&amp;Aのセカンドオピニオンとは、いま進めている会社の譲渡について、依頼先とは別の専門家に意見を聞くことです。医療のセカンドオピニオンと同じで、依頼先を変えるためではなく、納得して判断するために使います。</p>
<h2>確認できること</h2>
<ul>
<li>提示された譲渡価格が、決算内容や業種の相場から見て妥当な範囲か</li>
<li>報酬（手数料）の計算方法と、最終的に支払う金額の見込み</li>
<li>候補に挙がっている買い手が、自社に合っているか</li>
<li>基本合意書や最終契約書の条件で、見落としている点がないか</li>
<li>今後のスケジュールと、その中で社長が決めるべきこと</li>
</ul>
<h2>頼むタイミング</h2>
<p>早いほど選択肢が残ります。特に次の3つの場面は、あとから条件を変えにくくなる手前なので、意見を聞く価値があります。</p>
<ol>
<li><b>支援会社と契約する前。</b>報酬体系や契約期間は、契約後には変えにくい部分です。</li>
<li><b>基本合意の前。</b>価格と主な条件がここで固まります。独占交渉が始まると、他の候補と比べることが難しくなります。</li>
<li><b>最終契約の前。</b>表明保証や補償の範囲など、譲渡後の責任に関わる条件を確認します。</li>
</ol>
<h2>頼む前に確かめること</h2>
<p>依頼先との契約に秘密保持の定めがある場合、資料を第三者に見せてよい範囲が決まっています。まず契約書の該当箇所を確認し、必要なら依頼先に一言伝えてから進めるのが安全です。中小企業庁の「中小M&amp;Aガイドライン」にも、セカンドオピニオンについての考え方が書かれているので、あわせて確認しておくと安心です。</p>
<h2>費用の考え方</h2>
<p>セカンドオピニオンの費用は、時間単位の相談料から月額の顧問料まで、依頼先によって幅があります。「社長の左腕」では顧問契約の中で対応しており、初回30分のご相談は無料です。費用は内容を伺ったうえでお見積りします。</p>
''',
"baikyaku-junbi": '''
<p>会社の売却や事業承継を考え始めたとき、いきなり誰かに依頼する必要はありません。先に次の5つを整理しておくと、相談したときに話が早く、条件も比べやすくなります。</p>
<h2>1. なぜ譲るのか、いつまでに</h2>
<p>後継者がいない、体力の問題、事業をもっと伸ばしてほしい。理由によって、合う相手も進め方も変わります。「3年以内」「できれば来期中」など、おおよその時期も決めておきます。</p>
<h2>2. 譲ったあと、自分はどうしたいか</h2>
<p>すぐに引退するのか、数年は社長や顧問として残るのか。買い手の多くは一定期間の引き継ぎを望みます。残れる期間は、価格や条件の交渉材料になります。</p>
<h2>3. 譲れない条件</h2>
<p>従業員の雇用、社名、取引先との関係、拠点の維持。すべては通らないので、絶対に守りたいものを2つか3つに絞っておきます。</p>
<h2>4. 数字と資料の現在地</h2>
<p>直近3期分の決算書、借入金の残高と個人保証の有無、役員報酬や私的な経費など、実態の利益を計算するための情報を手元に集めます。この段階で完璧である必要はありません。</p>
<h2>5. 社長個人と会社の線引き</h2>
<p>社長個人が会社に貸しているお金、会社名義の車や保険、自宅を担保にした借入など、個人と会社が混ざっている部分を書き出します。譲渡の前に整理が必要になることが多い項目です。</p>
<h2>整理したあとに</h2>
<p>ここまでまとまれば、会社のおおよその価値と、現実的な選択肢が見えてきます。売ると決めていない段階でも、相談する意味は十分にあります。</p>
''',
"keiyaku-kakunin": '''
<p>会社の譲渡を進めるとき、多くの場合はM&amp;A仲介会社やFA（ファイナンシャル・アドバイザー）と契約を結びます。契約の内容は会社ごとに違うため、署名の前に次の項目を確認しておくと、あとで迷うことが減ります。</p>
<h2>仲介とFAの違い</h2>
<p>仲介は、売り手と買い手の間に立って成約をまとめる役割です。FAは、どちらか一方の側について助言します。どちらが良い悪いではなく、役割が違います。自社の規模や希望に合うほうを選びます。</p>
<h2>報酬の計算方法</h2>
<ul>
<li><b>何を基準に計算するか。</b>同じ「レーマン方式」でも、株式の譲渡価額を基準にする場合と、負債を含めた総資産などを基準にする場合があり、金額が大きく変わります。</li>
<li><b>最低報酬はいくらか。</b>譲渡価格が小さい場合、最低報酬のほうが適用されることがあります。</li>
<li><b>着手金・月額報酬・中間金の有無。</b>成約しなかった場合に戻るかどうかも確認します。</li>
</ul>
<h2>契約の期間と範囲</h2>
<ul>
<li><b>専任かどうか。</b>専任契約の場合、他社に並行して相談できる範囲が決まっています。</li>
<li><b>契約期間と中途解約。</b>期間の長さ、更新の方法、途中でやめるときの手続きを確認します。</li>
<li><b>契約終了後の扱い（テール条項）。</b>契約が終わったあとでも、紹介を受けた相手と成約した場合に報酬が発生する期間と対象を確認します。</li>
</ul>
<h2>担当者と進め方</h2>
<p>実際に動くのは担当者です。同じ業種や規模の経験があるか、買い手候補をどう探すのか、連絡の頻度はどのくらいかを、契約の前に聞いておきます。</p>
<h2>参考になる資料</h2>
<p>中小企業庁の「中小M&amp;Aガイドライン」には、支援会社との契約で確認すべき点が整理されています。契約前に一度目を通しておくと、説明を受けるときの理解が早くなります。</p>
''',
}

for _f in ('articles_new.py','articles_dec18a.py','articles_dec18b.py','articles_dec22a.py','articles_dec22b.py','articles_dec31.py','articles_jan2.py','articles_feb.py'):
    exec(open(os.path.join(SRC,_f),encoding='utf-8').read())

# 検索結果に出る題名（<title>）。ページの見出し（h1）と一覧の題名はそのままで、検索される言葉を前に置く
SEO_TITLE = {
 'keibi-kaisha-baikyaku': '警備会社の売却・事業承継。警備業の認定と買い手が見る5つの点',
 'shogai-fukushi-baikyaku': '障害福祉サービスの事業譲渡と売却。2026年6月からの報酬の新ルール',
 'baikyaku-junbi': '会社売却の準備。相談する前に整理したい5つのこと',
 'taxi-bus-baikyaku': 'タクシー・貸切バスの事業譲渡と売却。認可の日数と買い手が見る5つの点',
 'jinzai-haken-baikyaku': '人材派遣・人材紹介会社の売却。許可の扱いと買い手が見る5つの点',
 'soko-baikyaku': '倉庫業の売却・事業譲渡。登録の承継の届出と買い手が見る5つの点',
 'ryokan-baikyaku': '旅館・ホテルの売却・事業譲渡。旅館業の承認と温泉の手続き',
 'denki-setsubi-baikyaku': '電気工事・設備工事会社の売却。許可・登録・水道の指定の引き継ぎ方',
 'esthe-baikyaku': 'エステ・脱毛サロンの売却・事業譲渡。前受金の計算と契約の引き継ぎ',
 'petshop-baikyaku': 'ペットショップ・トリミングサロンの売却。登録の扱いと5つの確認点',
 'lpgas-baikyaku': 'LPガス販売店の売却・事業譲渡。登録の承継と三部料金制の確認点',
 'cleaning-baikyaku': 'クリーニング店の売却・事業譲渡。承継の届出と買い手が見る5つの点',
 'biyoshitsu-baikyaku': '美容室の事業譲渡・売却。保健所の承継の届出と買い手が見る5つの点',
 'kaitai-kaisha-tegami': 'M&amp;Aの手紙・電話が届いたら。返事の前に決めておくことと断り方',
 'kaigo-jigyosho-baikyaku': '介護事業所の事業譲渡と売却。デイサービス・訪問介護の指定の手続き',
 'kensetsu-kaisha-baikyaku': '建設会社の売却・事業譲渡。建設業許可の引き継ぎと買い手が見る5つの点',
 'seizogyo-kaisha-baikyaku': '製造業の会社売却・事業承継。買い手が工場で確かめる5つのこと',
 'kaisha-baikyaku-kakaku': '会社売却の価格の決まり方。うちの会社はいくらで売れるのか',
 'kaisha-baikyaku-nagare': '会社売却の流れと期間。相談から引き継ぎまでの9段階',
 'second-opinion': 'M&amp;Aのセカンドオピニオンとは。確かめられる5つのことと頼む時期',
 'keiyaku-kakunin': 'M&amp;A仲介会社・FAの選び方。契約の前に確かめる報酬と条項',
 'kaisha-baikyaku-zeikin': '会社売却の税金と手取り。3億円で売った場合の計算例',
 'keieisha-hosho-kaijo': '会社売却と個人保証（経営者保証）の解除。流れと契約の要点',
 'jugyoin-torihikisaki-tsutaekata': '会社売却を社員・取引先に伝える時期と順番',
 'chozai-yakkyoku-baikyaku': '調剤薬局の売却・事業譲渡。2026年度改定後に確かめる5つのこと',
 'unso-kaisha-baikyaku': '運送会社の売却・事業承継。残業代など買い手が見る5つの点',
 'it-ses-kaisha-baikyaku': 'SES・システム開発会社の売却。買い手が見る5つの点',
 'inshokuten-baikyaku': '飲食店の事業譲渡・売却。営業許可の引き継ぎと貸主の承諾',
 'kihon-goi-ikohyomei': '基本合意書と意向表明書の違い。署名で決まること、まだ動くこと',
 'fudosan-kanri-baikyaku': '不動産管理会社の売却・事業承継。管理戸数の中身で決まる価値',
 'baishu-kansa-junbi': '買収監査（DD）で売り手が聞かれること。準備する資料の一覧',
 'jidosha-seibi-baikyaku': '自動車整備工場の売却・事業承継。認証の引き継ぎと買い手が見る5つの点',
 'hyomei-hosho-hosho': 'M&amp;Aの表明保証と補償。売り手が交渉する4つの点',
 'kaite-sagashikata': '会社売却の買い手の探し方。4種類の買い手と候補の比べ方',
 'sanpai-kaisha-baikyaku': '産廃処理会社の売却・事業承継。許可と施設の扱い',
 'jigyo-shokei-ma-hojokin': '事業承継・M&amp;A補助金で売り手が使える枠と4つの注意',
 'shinzoku-jugyoin-daisansha': '親族承継・従業員承継・M&amp;Aの比較。子どもが継がない会社の選択肢',
}
# 「あわせて読む」に出す記事。未公開のものは自動で飛ばし、足りない分は同じカテゴリの新しい順で補う
REL = {
 'taxi-bus-baikyaku': ['unso-kaisha-baikyaku', 'kabushiki-joto-jigyo-joto', 'baishu-kansa-junbi', 'jugyoin-torihikisaki-tsutaekata', 'kaisha-baikyaku-kakaku'],
 'jinzai-haken-baikyaku': ['it-ses-kaisha-baikyaku', 'kabushiki-joto-jigyo-joto', 'jugyoin-torihikisaki-tsutaekata', 'kaisha-baikyaku-kakaku', 'baishu-kansa-junbi'],
 'soko-baikyaku': ['unso-kaisha-baikyaku', 'fudosan-kanri-baikyaku', 'kabushiki-joto-jigyo-joto', 'baishu-kansa-junbi', 'kaisha-baikyaku-kakaku'],
 'ryokan-baikyaku': ['inshokuten-baikyaku', 'kabushiki-joto-jigyo-joto', 'akaji-kaisha-baikyaku', 'keieisha-hosho-kaijo', 'kaisha-baikyaku-kakaku'],
 'denki-setsubi-baikyaku': ['kensetsu-kaisha-baikyaku', 'kabushiki-joto-jigyo-joto', 'baishu-kansa-junbi', 'kaisha-baikyaku-kakaku', 'jugyoin-torihikisaki-tsutaekata'],
 'esthe-baikyaku': ['biyoshitsu-baikyaku', 'kabushiki-joto-jigyo-joto', 'jugyoin-torihikisaki-tsutaekata', 'kaisha-baikyaku-kakaku', 'baishu-kansa-junbi'],
 'petshop-baikyaku': ['biyoshitsu-baikyaku', 'kabushiki-joto-jigyo-joto', 'jugyoin-torihikisaki-tsutaekata', 'kaisha-baikyaku-kakaku', 'baikyaku-junbi'],
 'lpgas-baikyaku': ['kabushiki-joto-jigyo-joto', 'unso-kaisha-baikyaku', 'baishu-kansa-junbi', 'kaisha-baikyaku-kakaku', 'keieisha-hosho-kaijo'],
 'cleaning-baikyaku': ['biyoshitsu-baikyaku', 'seizogyo-kaisha-baikyaku', 'kabushiki-joto-jigyo-joto', 'baishu-kansa-junbi', 'kaisha-baikyaku-kakaku'],
 'biyoshitsu-baikyaku': ['inshokuten-baikyaku', 'kabushiki-joto-jigyo-joto', 'jugyoin-torihikisaki-tsutaekata', 'kaisha-baikyaku-kakaku', 'akaji-kaisha-baikyaku'],
 'kaitai-kaisha-tegami': ['baikyaku-junbi', 'kaisha-baikyaku-nagare', 'kaite-sagashikata', 'keiyaku-kakunin', 'kaisha-baikyaku-kakaku'],
 'kaigo-jigyosho-baikyaku': ['shogai-fukushi-baikyaku', 'kabushiki-joto-jigyo-joto', 'akaji-kaisha-baikyaku', 'jugyoin-torihikisaki-tsutaekata', 'kaisha-baikyaku-kakaku'],
 'shogai-fukushi-baikyaku': ['kaigo-jigyosho-baikyaku', 'kabushiki-joto-jigyo-joto', 'chozai-yakkyoku-baikyaku', 'jugyoin-torihikisaki-tsutaekata', 'kaisha-baikyaku-kakaku'],
 'chozai-yakkyoku-baikyaku': ['kaigo-jigyosho-baikyaku', 'kabushiki-joto-jigyo-joto', 'kaisha-baikyaku-kakaku', 'kaisha-baikyaku-zeikin', 'jugyoin-torihikisaki-tsutaekata'],
 'kensetsu-kaisha-baikyaku': ['kabushiki-joto-jigyo-joto', 'keieisha-hosho-kaijo', 'kaisha-baikyaku-kakaku', 'fudosan-kanri-baikyaku', 'baishu-kansa-junbi'],
 'seizogyo-kaisha-baikyaku': ['kaisha-baikyaku-kakaku', 'keieisha-hosho-kaijo', 'baishu-kansa-junbi', 'jugyoin-torihikisaki-tsutaekata', 'kaisha-baikyaku-zeikin'],
 'unso-kaisha-baikyaku': ['kabushiki-joto-jigyo-joto', 'baishu-kansa-junbi', 'jidosha-seibi-baikyaku', 'kaisha-baikyaku-kakaku', 'keieisha-hosho-kaijo'],
 'it-ses-kaisha-baikyaku': ['jugyoin-torihikisaki-tsutaekata', 'kaisha-baikyaku-kakaku', 'kabushiki-joto-jigyo-joto', 'baishu-kansa-junbi', 'kaisha-baikyaku-zeikin'],
 'inshokuten-baikyaku': ['kabushiki-joto-jigyo-joto', 'akaji-kaisha-baikyaku', 'kaisha-baikyaku-kakaku', 'keieisha-hosho-kaijo', 'kaite-sagashikata'],
 'fudosan-kanri-baikyaku': ['kensetsu-kaisha-baikyaku', 'kabushiki-joto-jigyo-joto', 'kaisha-baikyaku-kakaku', 'baishu-kansa-junbi', 'kaisha-baikyaku-zeikin'],
 'jidosha-seibi-baikyaku': ['unso-kaisha-baikyaku', 'kabushiki-joto-jigyo-joto', 'kaisha-baikyaku-kakaku', 'seizogyo-kaisha-baikyaku', 'keieisha-hosho-kaijo'],
 'keibi-kaisha-baikyaku': ['kabushiki-joto-jigyo-joto', 'baishu-kansa-junbi', 'kaisha-baikyaku-kakaku', 'jugyoin-torihikisaki-tsutaekata', 'unso-kaisha-baikyaku'],
 'sanpai-kaisha-baikyaku': ['kabushiki-joto-jigyo-joto', 'kensetsu-kaisha-baikyaku', 'unso-kaisha-baikyaku', 'baishu-kansa-junbi', 'kaisha-baikyaku-kakaku'],
 'kaisha-baikyaku-kakaku': ['kaisha-baikyaku-zeikin', 'kaisha-baikyaku-nagare', 'akaji-kaisha-baikyaku', 'baishu-kansa-junbi', 'second-opinion'],
 'kaisha-baikyaku-zeikin': ['kaisha-baikyaku-kakaku', 'kabushiki-joto-jigyo-joto', 'keieisha-hosho-kaijo', 'kaisha-baikyaku-nagare', 'jigyo-shokei-ma-hojokin'],
 'kaisha-baikyaku-nagare': ['baikyaku-junbi', 'kaisha-baikyaku-kakaku', 'kihon-goi-ikohyomei', 'keiyaku-kakunin', 'kaite-sagashikata'],
 'baikyaku-junbi': ['kaisha-baikyaku-nagare', 'kaisha-baikyaku-kakaku', 'shinzoku-jugyoin-daisansha', 'keiyaku-kakunin', 'kaisha-baikyaku-zeikin'],
 'keieisha-hosho-kaijo': ['hyomei-hosho-hosho', 'kaisha-baikyaku-zeikin', 'akaji-kaisha-baikyaku', 'kaisha-baikyaku-nagare', 'second-opinion'],
 'kabushiki-joto-jigyo-joto': ['kaisha-baikyaku-zeikin', 'kensetsu-kaisha-baikyaku', 'kaigo-jigyosho-baikyaku', 'inshokuten-baikyaku', 'kaisha-baikyaku-nagare'],
 'akaji-kaisha-baikyaku': ['kaisha-baikyaku-kakaku', 'keieisha-hosho-kaijo', 'shinzoku-jugyoin-daisansha', 'kaigo-jigyosho-baikyaku', 'baikyaku-junbi'],
 'jugyoin-torihikisaki-tsutaekata': ['kaisha-baikyaku-nagare', 'kihon-goi-ikohyomei', 'baishu-kansa-junbi', 'keieisha-hosho-kaijo', 'baikyaku-junbi'],
 'kihon-goi-ikohyomei': ['baishu-kansa-junbi', 'hyomei-hosho-hosho', 'second-opinion', 'kaisha-baikyaku-nagare', 'kaisha-baikyaku-kakaku'],
 'baishu-kansa-junbi': ['kihon-goi-ikohyomei', 'hyomei-hosho-hosho', 'kaisha-baikyaku-kakaku', 'baikyaku-junbi', 'second-opinion'],
 'hyomei-hosho-hosho': ['baishu-kansa-junbi', 'kihon-goi-ikohyomei', 'keieisha-hosho-kaijo', 'second-opinion', 'kaisha-baikyaku-nagare'],
 'kaite-sagashikata': ['keiyaku-kakunin', 'kaisha-baikyaku-nagare', 'second-opinion', 'kihon-goi-ikohyomei', 'kaisha-baikyaku-kakaku'],
 'jigyo-shokei-ma-hojokin': ['keiyaku-kakunin', 'kaisha-baikyaku-nagare', 'kaisha-baikyaku-zeikin', 'shinzoku-jugyoin-daisansha', 'baikyaku-junbi'],
 'shinzoku-jugyoin-daisansha': ['baikyaku-junbi', 'kaisha-baikyaku-nagare', 'keieisha-hosho-kaijo', 'kaisha-baikyaku-kakaku', 'jigyo-shokei-ma-hojokin'],
 'second-opinion': ['keiyaku-kakunin', 'kihon-goi-ikohyomei', 'kaisha-baikyaku-kakaku', 'hyomei-hosho-hosho', 'kaisha-baikyaku-nagare'],
 'keiyaku-kakunin': ['second-opinion', 'kaisha-baikyaku-nagare', 'kaite-sagashikata', 'kaisha-baikyaku-kakaku', 'jigyo-shokei-ma-hojokin'],
}
# 本文中の言葉から、くわしい記事へのリンクを自動で付ける（1記事5本まで、同じ行き先は1回、公開済みの記事だけ）
INLINE = [
 ('keieisha-hosho-kaijo', ['個人保証', '経営者保証']),
 ('baishu-kansa-junbi', ['買収監査', 'デューデリジェンス']),
 ('hyomei-hosho-hosho', ['表明保証']),
 ('kihon-goi-ikohyomei', ['基本合意書', '意向表明書', '基本合意']),
 ('kaisha-baikyaku-zeikin', ['手取り', '譲渡所得']),
 ('kabushiki-joto-jigyo-joto', ['株式譲渡と事業譲渡', '事業譲渡', '株式譲渡']),
 ('jugyoin-torihikisaki-tsutaekata', ['従業員に伝える', '社員に伝える', '職員や利用者', '従業員や取引先', '取引先に伝える', '伝える時期']),
 ('kaisha-baikyaku-kakaku', ['譲渡価格', '企業価値', '価格の目安']),
 ('jigyo-shokei-ma-hojokin', ['補助金']),
 ('akaji-kaisha-baikyaku', ['債務超過', '赤字の会社', '赤字でも']),
 ('keiyaku-kakunin', ['専任条項', '仲介会社やFA', 'M&amp;A仲介会社', '仲介会社']),
 ('second-opinion', ['セカンドオピニオン']),
 ('kaite-sagashikata', ['買い手候補', '相手探し', '買い手を探']),
 ('shinzoku-jugyoin-daisansha', ['親族内承継', '従業員承継', '親族や社員', '後継者がいない', '後継者を探']),
 ('kaisha-baikyaku-nagare', ['半年から1年', '成約まで', '全体の流れ']),
]
def add_links(slug, body, limit=5):
    live = {p[0] for p in POSTS}
    done = set(re.findall(r'href="/column/([a-z0-9-]+)/"', body)); used = 0
    blocks = re.split(r'(<p>.*?</p>|<li>.*?</li>)', body, flags=re.S)
    # 冒頭の要点まとめと、図の出典にはリンクを付けない
    pt = body.find('</nav>'); pos = 0; busy = set()
    for i, b in enumerate(blocks):
        if pos < pt or '出典：' in b: busy.add(i)
        pos += len(b)
    for target, words in INLINE:
        if used >= limit: break
        if target == slug or target in done or target not in live: continue
        hit = False
        for w in words:
            for i, b in enumerate(blocks):
                if i in busy or not b.startswith(('<p>', '<li>')) or '<a ' in b or w not in re.sub(r'<b>.*?</b>', '', b): continue
                j = next(m.start() for m in re.finditer(re.escape(w), b) if b[:m.start()].count('<b>') == b[:m.start()].count('</b>')); blocks[i] = b[:j] + f'<a href="/column/{target}/">{w}</a>' + b[j+len(w):]; busy.add(i); used += 1; hit = True; break
            if hit: break
    return ''.join(blocks)

def related(slug):
    live = {p[0]: p[1] for p in POSTS}
    want = [x for x in REL.get(slug, []) if x in live]
    want += [p[0] for p in sorted(POSTS, key=lambda x: CAT.get(x[0]) != CAT.get(slug)) if p[0] not in want and p[0] != slug]
    return [(x, live[x]) for x in want[:5]]

for slug, title, desc, date in POSTS:
    ld = [{"@type": "Article", "headline": title, "description": desc, "datePublished": date, "dateModified": UPDATED.get(slug, date), "inLanguage": "ja",
           "mainEntityOfPage": f"{BASE}/column/{slug}/", "image": BASE + "/ogp.jpg",
           "author": {"@id": BASE + "/#rep"}, "publisher": {"@id": BASE + "/#org"}},
          {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "トップ", "item": BASE + "/"},
              {"@type": "ListItem", "position": 2, "name": "コラム", "item": BASE + "/column/"},
              {"@type": "ListItem", "position": 3, "name": title, "item": f"{BASE}/column/{slug}/"}]}]
    extra = ''
    if slug in FAQS:
        ld.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS[slug]]})
        extra += ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS[slug])
    if slug in SOURCES:
        extra += '<div class="sources"><b>参考にした公的資料</b><ul>' + ''.join((f'<li><a href="{u}" rel="noopener">{t}</a></li>' if u else f'<li>{t}</li>') for t, u in SOURCES[slug]) + '</ul><p>制度や税率は変わることがあります。実際の手続きの前に、最新の内容をご確認ください。</p></div>'
    y, m, d = date.split('-')
    upd = ''
    if slug in UPDATED:
        uy, um, ud = UPDATED[slug].split('-'); upd = f'（{uy}年{int(um)}月{int(ud)}日 更新）'
    hd = head(f"{title}｜社長の左腕", desc, f"/column/{slug}/", ld, 'article')
    if slug in SEO_TITLE: hd = re.sub(r'<title>.*?</title>', lambda _m: f'<title>{SEO_TITLE[slug]}｜社長の左腕</title>', hd, count=1)
    html = hd + f'''
<div class="wrap narrow article">
<p class="crumb"><a href="/">トップ</a> ／ <a href="/column/">コラム</a> ／ <a href="/column/#{CAT[slug]}">{CATSHORT[CAT[slug]]}</a></p>
<h1>{title}</h1>
<p class="date">{y}年{int(m)}月{int(d)}日{upd}　髙田 健史</p>
{add_links(slug, BODY[slug])}{extra}
<div class="author"><b>この記事を書いた人</b><p>髙田 健史（タカダコンサルティング株式会社 代表取締役）。キーエンスの営業を経て、M&amp;A仲介会社で副部長を務め、製造業・建設業・介護福祉などの譲渡案件に100件以上関わる。2026年に独立し、「社長の左腕」を運営。</p></div>
{CTA}
<h2>あわせて読む</h2>
<ul class="posts">{''.join(f'<li><a href="/column/{s2}/"><b>{t2}</b></a></li>' for s2,t2 in related(slug))}</ul>
<p style="margin:40px 0 72px"><a href="/column/">コラム一覧へ</a></p>
</div>
''' + FOOT
    write(f'column/{slug}/index.html', html)

col = head("コラム｜社長の左腕", "会社の売却・事業承継・M&Aの進め方について、経営者向けにまとめたコラムです。", "/column/") + '''
<div class="wrap narrow article">
<p class="crumb"><a href="/">トップ</a></p>
<h1>コラム</h1>
<p class="date">会社の譲渡・事業承継を考える経営者の方に向けて書いています。カテゴリを選ぶと、その記事の一覧に移動します。</p>
''' + cat_nav() + '''
''' + ''.join(f'<h2 id="{cid}">{cname}</h2><ul class="posts">' + ''.join(f'<li><a href="/column/{s}/"><b>{t}</b><span>{d}</span></a></li>' for s, t, d, _ in POSTS if CAT.get(s) == cid) + '</ul>' for cid, cname in CATS) + f'''
{CTA}
<div style="height:72px"></div>
</div>
''' + FOOT
write('column/index.html', col)


PRIV = head("個人情報の取り扱い｜社長の左腕", "社長の左腕（運営：タカダコンサルティング株式会社）における個人情報の取り扱いについて。", "/privacy/") + '''
<div class="wrap narrow article">
<p class="crumb"><a href="/">トップ</a></p>
<h1>個人情報の取り扱い</h1>
<p class="date">タカダコンサルティング株式会社（以下「当社」）は、「社長の左腕」を通じてお預かりする個人情報を、次のとおり取り扱います。</p>
<h2>取得する情報</h2>
<p>お問い合わせフォームにご入力いただいたご相談の種類、会社名、お名前、メールアドレス、電話番号、ご相談内容。あわせて、フォームを開く直前にご覧になっていた当サイトの記事のアドレスを記録します。どの記事がお役に立ったかを知り、内容を見直すために使います。</p>
<h2>利用目的</h2>
<ul><li>お問い合わせ・ご相談への回答とご連絡</li><li>ご依頼いただいた業務の遂行</li><li>上記に付随する事務手続き</li></ul>
<h2>第三者への提供</h2>
<p>法令に基づく場合を除き、ご本人の同意なく第三者に提供することはありません。</p>
<h2>業務の委託</h2>
<p>フォームの送信・受信には、外部のフォームサービス（米国 Formspree, Inc.）を利用しています。入力内容は同社のサーバーを経由して当社に届きます。</p>
<h2>安全管理</h2>
<p>お預かりした情報は、漏えい・紛失が起きないよう適切に管理し、利用目的の達成後は速やかに削除します。</p>
<h2>開示・訂正・削除のご請求</h2>
<p>ご本人からのご請求には、ご本人であることを確認したうえで速やかに対応します。<a href="/#contact">お問い合わせフォーム</a>からご連絡ください。</p>
<h2>改定</h2>
<p>本ページの内容は、必要に応じて見直すことがあります。</p>
<p class="small" style="margin:40px 0 72px">制定：2026年12月14日　改定：2026年12月23日　タカダコンサルティング株式会社　代表取締役 髙田 健史</p>
</div>
''' + FOOT
write('privacy/index.html', PRIV)

assert all(sl in CAT and sl in BODY and FAQS.get(sl) and SOURCES.get(sl) for sl, *_ in ALL_POSTS), 'カテゴリ未設定の記事があります'
for old, to in [('service', '/#service'), ('representative', '/#about'), ('company', '/#about'), ('faq', '/#faq')]:
    write(f'{old}/index.html', f'<!DOCTYPE html>\n<html lang="ja"><head><meta charset="UTF-8"><title>社長の左腕</title><link rel="canonical" href="{BASE}/"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"></head><body><p><a href="{to}">こちらのページに移動しました</a></p></body></html>\n')

write('404.html', head("ページが見つかりません｜社長の左腕", "お探しのページは見つかりませんでした。", "/404.html").replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="theme-color"') + '<div class="wrap narrow article"><h1>ページが見つかりません</h1><p>お探しのページは移動または削除された可能性があります。</p><p style="margin-bottom:96px"><a class="btn" href="/">トップへ戻る</a></p></div>' + FOOT)

_last = max([p[3] for p in POSTS] + list(UPDATED.values()))
urls = [('/', '1.0', max(_last, '2026-12-23')), ('/column/', '0.6', _last), ('/privacy/', '0.2', '2026-12-23')] + [(f'/column/{s}/', '0.8', UPDATED.get(s, d)) for s, _t, _d, d in POSTS]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{lm}</lastmod><priority>{p}</priority></url>\n' for u, p, lm in urls) + '</urlset>\n')

write('robots.txt', 'User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: ChatGPT-User\nAllow: /\n\nUser-agent: ClaudeBot\nAllow: /\n\nUser-agent: Claude-SearchBot\nAllow: /\n\nUser-agent: PerplexityBot\nAllow: /\n\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: ' + BASE + '/sitemap.xml\n')

write('llms.txt', f'''# 社長の左腕

> 会社の譲渡（売却）・事業承継を検討する中小企業の経営者のための顧問サービス。運営はタカダコンサルティング株式会社（2026年2月設立）。代表の髙田健史（元キーエンス営業、M&A仲介会社の元副部長、関与案件100件以上、向き合った経営者1,000人以上）が直接担当する。主な相談先は売上1〜50億円の中小企業で、製造業・建設業・介護福祉に特に経験が多い。

## サービス内容
- 企業価値の簡易算定
- 承継の選択肢の整理（親族・社員への承継、第三者への譲渡、継続）
- M&Aのセカンドオピニオン（受けている提案・条件・手数料の確認）
- 条件交渉・デューデリジェンスの準備
- M&A仲介会社・FAの選び方、契約内容の見方の相談

## 料金
- 初回相談：無料（30分）
- 顧問契約・譲渡の実行支援：個別見積り（問い合わせ）。顧問契約は半年ごとで自動更新なし
- 譲渡の実行支援（相手探しから成約まで）も依頼でき、支払い済みの顧問料は成功報酬から差し引く

## 対応
- オンライン・電話・メールで全国対応。首都圏は対面可
- 問い合わせ：{BASE}/#contact（2営業日以内に返信）

## ページ
- [トップ]({BASE}/)
''' + ''.join(f'- [{t}]({BASE}/column/{s}/)：{d}\n' for s, t, d, _ in POSTS))
print('built')
