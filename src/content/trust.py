# -*- coding: utf-8 -*-
"""Trust pages for K-TripKit (en / ja / zh-tw / zh-cn / ko).

Adds the Terms of Use, Contact and Editorial & Data Policy pages, and an
expanded About page (purpose, audience, operator ClayWorks, how data is
checked, affiliate transparency). es / id live in content/es.py and
content/id.py (the localize copy tables).
"""

TRUST = {
    "en": {
        "common": {"terms": "Terms of Use", "contact": "Contact", "editorial": "Editorial & Data Policy"},
        "about": {"body": """
<p>K-TripKit is a free set of tools and guides for people visiting Korea — especially for K-pop concerts, where a ticket drop, a tax refund and a last train can all ruin the same weekend. It is run by <b>ClayWorks</b>, an independent team in Seoul that builds small, focused travel and finance tools under the K-TripKit brand.</p>
<h2>Who it is for</h2>
<p>Travellers who plan their own trip: concert-goers, short-stay visitors and first-timers who need a straight answer about a fare, a refund band or the last train — in English, Spanish, Indonesian, Japanese, Traditional Chinese, Simplified Chinese or Korean. No account, no newsletter, no app install required.</p>
<h2>What the site does</h2>
<p>Ten browser-based tools (tax refund calculator, ticket clock, transit and taxi cards, emergency numbers, Korean numbers and more) plus data-backed guides. Every calculator runs in your browser: what you type is not sent to us.</p>
<h2>How the numbers are checked</h2>
<p>Every fare, refund band and timetable carries the date it was checked and a link to the official source — Seoul Metropolitan Government, VisitKorea, Korea Customs Service, the National Tax Service, AREX, Korea's public transit timetable data and the venue operators. Where an on-site counter differs from an official table, the page states the counter figure and the date it was seen. When a rule changes — as the Climate Card did on 1 October 2026 — the page is rewritten rather than patched. The full rules are on the <a href="/{{LANG}}/editorial/">Editorial &amp; Data Policy</a> page.</p>
<h2>How the site is funded</h2>
<p>K-TripKit is free. It is paid for by Google AdSense ads and by affiliate links to booking partners such as Klook and Airalo. Affiliate links are labelled, marked <code>rel="sponsored"</code>, and never change the order or the numbers in a tool result. Details are in the <a href="/{{LANG}}/editorial/">Editorial &amp; Data Policy</a>.</p>
<h2>What this site does not do</h2>
<p>It does not sell tickets, take bookings or process refunds. It does not store what you type: the calculators run in your browser. There is no account and no newsletter.</p>
<h2>Found something out of date?</h2>
<p>Fares and timetables change. If a number here does not match what you see at the station or the counter, trust the counter. Tell us through the <a href="/{{LANG}}/contact/">Contact</a> page or the <a href="/{{LANG}}/feedback/">feedback form</a> and we will check the source and correct the page.</p>
"""},
        "terms": {
            "title": "Terms of Use — K-TripKit",
            "desc": "The rules for using K-TripKit: information only, no bookings, affiliate links, and how changes are handled.",
            "h1": "Terms of Use",
            "body": """
<p class="tiny muted">Last updated: 23 December 2026</p>
<p>These terms apply when you use K-TripKit (ktripkit.com), operated by ClayWorks, Seoul, Republic of Korea ("K-TripKit", "we"). By using the site you accept them. If you do not agree, please do not use the site.</p>
<h2>What K-TripKit is</h2>
<p>K-TripKit is a free, independent information service: browser-based calculators, reference cards and guides for people travelling in Korea. It is not an official government or operator service, and it is not a ticket seller, travel agency, insurer or financial adviser.</p>
<h2>Information only — check the source on the day</h2>
<p>Fares, refund bands, timetables, opening hours and event dates change. We check every page against official sources and print the date it was checked, but we cannot promise that a figure is still current when you read it. Where the station sign, ticket machine or counter says something different, the operator's figure is the one that applies. Nothing on the site is legal, tax or financial advice.</p>
<h2>No bookings, no accounts</h2>
<p>We do not sell tickets, accept bookings, process payments or handle tax refunds. Any purchase link that leaves K-TripKit — for example to a booking partner or an official operator — is governed by that provider's own terms.</p>
<h2>Advertising and affiliate links</h2>
<p>The site is free and is funded by Google AdSense advertising and by affiliate links to partners such as Klook and Airalo. Affiliate links are labelled and marked <code>rel="sponsored"</code>. If you buy through one, we may receive a commission at no extra cost to you. Partners never pay to change a fare, a ranking or a calculation result. Details are in the <a href="/{{LANG}}/editorial/">Editorial &amp; Data Policy</a>.</p>
<h2>Acceptable use</h2>
<p>You may use the tools and share links to your own results for personal, non-commercial purposes. Do not scrape the site at a load that disrupts it, copy the guides wholesale, or use the site in a way that breaks the law. The text, tools, illustrations and design are our work or used with permission.</p>
<h2>Third-party links and services</h2>
<p>Links to other sites are offered for convenience. We are not responsible for their content, availability or privacy practices.</p>
<h2>Limitation of liability</h2>
<p>The site is provided as is. To the extent permitted by law, ClayWorks is not liable for any loss arising from use of the site or from reliance on a figure before it is confirmed with the operator. Nothing in these terms limits rights that cannot be limited under Korean law.</p>
<h2>Changes and governing law</h2>
<p>We may update these terms when the site or the law changes; the date above shows the current version. These terms are governed by the laws of the Republic of Korea, with the courts of Seoul as the agreed forum. Questions: <a href="/{{LANG}}/contact/">Contact us</a> or email <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a>.</p>
""",
        },
        "contact": {
            "title": "Contact — K-TripKit",
            "desc": "Reach the K-TripKit team: corrections, outdated fares, feedback, press and partnership enquiries. Email hsangwoo84@gmail.com.",
            "h1": "Contact",
            "body": """
<p>K-TripKit is run by a small independent team at ClayWorks in Seoul. We read every message and answer corrections first.</p>
<h2>Fastest way to reach us</h2>
<ul>
<li><b>Email:</b> <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a></li>
<li><b>Feedback form:</b> <a href="/{{LANG}}/feedback/">/{{LANG}}/feedback/</a> — report a wrong fare, a broken tool or a missing concert.</li>
</ul>
<p>We usually reply within 2 business days (Korea Standard Time, UTC+9).</p>
<h2>Reporting an error</h2>
<p>If a fare, refund band, timetable or price on a page does not match what you saw, send the page address, the figure on the page, what you saw instead and — if you have it — a photo of the sign or receipt. We check the official source and correct the page, then note the revision date.</p>
<h2>Other enquiries</h2>
<p>Press, partnerships, translation corrections and advertising questions are welcome at the same address. We do not accept paid placement in tool results or rankings; see the <a href="/{{LANG}}/editorial/">Editorial &amp; Data Policy</a>.</p>
<h2>Who answers</h2>
<p>ClayWorks · K-TripKit · Seoul, Republic of Korea. For privacy requests, see the <a href="/{{LANG}}/privacy/">Privacy Policy</a>.</p>
""",
        },
        "editorial": {
            "title": "Editorial & Data Policy — K-TripKit",
            "desc": "Where K-TripKit's fares, refund tables and timetables come from, how often they are checked, and how ads and affiliate links are handled.",
            "h1": "Editorial & Data Policy",
            "body": """
<p class="tiny muted">Last updated: 23 December 2026</p>
<p>This page explains who writes K-TripKit, where the numbers come from, how often they are checked, and how the site is funded.</p>
<h2>Who is responsible</h2>
<p>K-TripKit is published by ClayWorks, an independent team in Seoul. Every page is prepared and reviewed in-house; nothing is published without being checked against the source values the tools use.</p>
<h2>Official sources first</h2>
<p>Fares, refund bands, timetables, opening hours and emergency numbers are taken from primary sources: Seoul Metropolitan Government, VisitKorea (Korea Tourism Organization), Korea Customs Service and the National Tax Service, AREX, Korea's public transit timetable data, venue operators, and the official ticketing pages of each event. Each tool and guide lists its sources with links and the date checked.</p>
<p>Where an on-site counter or machine differs from a published table — for example a venue locker price or a taxi meter — the page gives the counter figure and the date it was observed, and notes the official figure alongside it.</p>
<h2>How often data is checked</h2>
<p>Each page shows its own "Checked" date. High-change pages (fares, transit passes, concert and ticket schedules, emergency numbers) are reviewed before each travel season and whenever an operator announces a change. When a rule changes, the page is rewritten — not patched line by line — and the date is updated. Corrections reported through the <a href="/{{LANG}}/contact/">Contact</a> page are checked against the source before anything is changed.</p>
<h2>Languages</h2>
<p>Tools and guides are published in English, Spanish, Indonesian, Japanese, Traditional Chinese, Simplified Chinese and Korean. Translations follow the English original and use the same underlying numbers; where a local name or a note matters for travellers, the local-language version may add a line of explanation.</p>
<h2>Advertising and affiliate links</h2>
<p>K-TripKit is free to use and is funded by Google AdSense advertising and affiliate links to booking partners such as Klook and Airalo. Affiliate links are labelled as such, carry <code>rel="sponsored"</code>, and appear only where a visitor is about to book a related service. They never affect the order of a comparison, a calculated amount, or the choice of sources. We do not accept payment to place an article, a tool result or a ranking.</p>
<h2>Corrections</h2>
<p>If a number here does not match what you see at the station or the counter, trust the counter and tell us through the <a href="/{{LANG}}/contact/">Contact</a> page. See also the <a href="/{{LANG}}/about/">About</a> page and the <a href="/{{LANG}}/terms/">Terms of Use</a>.</p>
""",
        },
    },
    "ja": {
        "common": {"terms": "利用規約", "contact": "お問い合わせ", "editorial": "編集・データ方針"},
        "about": {"body": """
<p>K-TripKitは、韓国を訪れる人——とくにK-POPコンサートのために来る人——のための無料ツールとガイドです。チケット販売、免税還付、終電のどれかで週末が台無しになるのを防ぐために作っています。ソウルで旅行・金融ツールを作る独立チーム<b>ClayWorks</b>が運営しています。</p>
<h2>だれのためのサイトか</h2>
<p>自分で旅を組む人向けです。コンサート目当ての人、短い滞在の人、初めての訪韓で運賃・還付の段階・終電をすぐ確かめたい人。対応言語は英語、スペイン語、インドネシア語、日本語、繁体字中国語、簡体字中国語、韓国語の7言語です。アカウントもメルマガもアプリのインストールも不要です。</p>
<h2>このサイトにあるもの</h2>
<p>ブラウザ内で動く10種類のツール（免税還付計算、チケット時計、交通カード、タクシーカード、緊急番号、韓国語の数字など）と、数字の裏付けのあるガイドです。計算はすべてブラウザ内で完結し、入力内容は当方に送信されません。</p>
<h2>数字の確認方法</h2>
<p>運賃、還付の段階、時刻表にはすべて確認日と公式出典へのリンクを付けています。ソウル市、韓国観光公社、韓国関税庁、国税庁、AREX、国土交通部の公共交通時刻表、会場運営者です。現場のカウンターや券売機の表示が公式表と違う場合は、カウンターの金額と確認日を併記し、公式の金額と並べて示します。ルールが変わったとき（2026年10月1日の気候同行カードなど）は、継ぎ足さずに書き直します。詳しくは<a href="/{{LANG}}/editorial/">編集・データ方針</a>をご覧ください。</p>
<h2>運営資金について</h2>
<p>K-TripKitは無料です。Google AdSenseの広告と、Klook・Airaloなどの予約パートナーへのアフィリエイトリンクで運営費をまかなっています。アフィリエイトリンクには表示と<code>rel="sponsored"</code>を付け、比較の順序やツールの計算結果を変えることはありません。詳しくは<a href="/{{LANG}}/editorial/">編集・データ方針</a>に書いています。</p>
<h2>このサイトがやらないこと</h2>
<p>チケット販売、予約、還付手続きは行いません。入力内容も保存しません。計算はブラウザ内で完結します。アカウントもメルマガもありません。</p>
<h2>古い情報を見つけたら</h2>
<p>運賃と時刻表は変わります。駅やレジの表示と違う場合は、その場の表示が正しいです。<a href="/{{LANG}}/contact/">お問い合わせ</a>ページか<a href="/{{LANG}}/feedback/">フィードバック</a>から知らせてください。出典を確認して修正し、更新日を記録します。</p>
"""},
        "terms": {
            "title": "利用規約 — K-TripKit",
            "desc": "K-TripKitを使うときのルール：情報提供のみ、予約不可、アフィリエイトリンク、変更の扱い方について。",
            "h1": "利用規約",
            "body": """
<p class="tiny muted">最終更新：2026年12月23日</p>
<p>本規約は、ClayWorks（大韓民国ソウル）が運営するK-TripKit（ktripkit.com）を利用する際に適用されます。利用することで本規約に同意したものとみなします。同意いただけない場合はご利用をお控えください。</p>
<h2>K-TripKitとは</h2>
<p>K-TripKitは、韓国を旅行する人向けの無料の独立系情報サービスです。ブラウザ内で動く計算機、参照カード、ガイドを提供します。政府や運営会社の公式サービスではなく、チケット販売、旅行代理店、保険、金融助言を行うものでもありません。</p>
<h2>情報提供のみ — 当日は公式表示を確認</h2>
<p>運賃、還付の段階、時刻表、営業時間、公演日程は変わります。当サイトは公式出典で各ページを確認し確認日を記載しますが、閲覧時に同じ数字であることは保証できません。駅の表示、券売機、カウンターの金額と違う場合は、運営者の表示が優先されます。当サイトの内容は法的・税務的・金融的な助言ではありません。</p>
<h2>予約・アカウントはありません</h2>
<p>当サイトはチケット販売、予約受付、決済、還付手続きを行いません。K-TripKitから外部へ出る購入リンク（予約パートナーや公式運営者など）には、その提供者の規約が適用されます。</p>
<h2>広告とアフィリエイトリンク</h2>
<p>当サイトは無料で、Google AdSenseの広告とKlook・Airaloなどのアフィリエイトリンクで運営されています。アフィリエイトリンクには表示と<code>rel="sponsored"</code>を付けます。リンク経由で購入されても、利用者に追加負担はなく、当方に手数料が入ることがあります。提携先が運賃、順位、計算結果を変えるために支払うことはありません。詳細は<a href="/{{LANG}}/editorial/">編集・データ方針</a>をご覧ください。</p>
<h2>利用のしかた</h2>
<p>ツールの利用と、ご自身の結果の共有リンク作成は、個人的・非商業的な範囲で自由です。サイトに負荷をかけるスクレイピング、ガイドの丸ごと転載、違法な利用は禁止します。文章、ツール、イラスト、デザインは当方の制作物または許諾を得たものです。</p>
<h2>外部リンクとサービス</h2>
<p>外部サイトへのリンクは便宜のために置いています。その内容、可用性、個人情報の扱いについては責任を負いません。</p>
<h2>責任の制限</h2>
<p>当サイトは現状のまま提供します。法律が認める範囲で、ClayWorksは当サイトの利用、または運営者への確認前の数字に依拠したことから生じる損失について責任を負いません。韓国法上制限できない権利は本規約で制限されません。</p>
<h2>変更と準拠法</h2>
<p>サイトや法令の変更に応じて本規約を改定することがあります。最新版の日付は上に示しています。本規約は大韓民国法に準拠し、ソウルを管轄裁判所とします。お問い合わせ：<a href="/{{LANG}}/contact/">お問い合わせ</a>、または <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a>。</p>
""",
        },
        "contact": {
            "title": "お問い合わせ — K-TripKit",
            "desc": "K-TripKitへの連絡先：誤りの指摘、古い運賃、感想、取材・提携の相談。メール hsangwoo84@gmail.com。",
            "h1": "お問い合わせ",
            "body": """
<p>K-TripKitはソウルのClayWorksの小さな独立チームが運営しています。すべてのメッセージに目を通し、誤りの訂正を優先して返答します。</p>
<h2>いちばん早い連絡方法</h2>
<ul>
<li><b>メール：</b><a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a></li>
<li><b>フィードバックフォーム：</b><a href="/{{LANG}}/feedback/">/{{LANG}}/feedback/</a> — 運賃の誤り、動かないツール、載っていない公演の報告に。</li>
</ul>
<p>通常2営業日以内（韓国標準時、UTC+9）に返信します。</p>
<h2>誤りを報告する</h2>
<p>ページの運賃・還付の段階・時刻表・価格が実際に見たものと違う場合は、ページのURL、載っている数字、実際に見た数字、できれば表示やレシートの写真を送ってください。公式出典を確認して直し、更新日を記録します。</p>
<h2>その他のお問い合わせ</h2>
<p>取材、提携、翻訳の訂正、広告の相談も同じアドレスで受け付けます。ツールの結果や順位への有料掲載はお受けしていません。<a href="/{{LANG}}/editorial/">編集・データ方針</a>をご覧ください。</p>
<h2>対応するチーム</h2>
<p>ClayWorks · K-TripKit · 大韓民国ソウル。個人情報に関する依頼は<a href="/{{LANG}}/privacy/">プライバシーポリシー</a>をご確認ください。</p>
""",
        },
        "editorial": {
            "title": "編集・データ方針 — K-TripKit",
            "desc": "K-TripKitの運賃・還付表・時刻表の出典、確認の周期、広告とアフィリエイトリンクの扱いについて。",
            "h1": "編集・データ方針",
            "body": """
<p class="tiny muted">最終更新：2026年12月23日</p>
<p>このページでは、K-TripKitを誰が書き、数字がどこから来て、どのくらいの頻度で確認し、どのように運営費をまかなっているかを説明します。</p>
<h2>責任の所在</h2>
<p>K-TripKitはソウルの独立チームClayWorksが発行しています。各ページは社内で作成・確認し、ツールが使う元の値を照合せずに公開することはありません。</p>
<h2>公式出典を優先</h2>
<p>運賃、還付の段階、時刻表、営業時間、緊急番号は一次情報から取っています。ソウル市、韓国観光公社（VisitKorea）、韓国関税庁、国税庁、AREX、国土交通部の公共交通時刻表、会場運営者、各公演の公式チケットページです。ツールとガイドには出典リンクと確認日を記載しています。</p>
<p>現場のカウンターや機器の表示が公開表と違う場合（会場ロッカーの料金、タクシーメーターなど）は、現場の数字と確認日を記載し、公式の数字も併記します。</p>
<h2>データ確認の周期</h2>
<p>各ページに「確認日」を表示しています。変更の多いページ（運賃、交通パス、公演・チケット日程、緊急番号）は、旅行シーズンの前と、運営者の発表があった都度見直します。ルールが変わったときは行を継ぎ足すのではなく、ページを書き直して日付を更新します。<a href="/{{LANG}}/contact/">お問い合わせ</a>から届いた訂正は、出典を確認してから反映します。</p>
<h2>言語</h2>
<p>ツールとガイドは英語、スペイン語、インドネシア語、日本語、繁体字中国語、簡体字中国語、韓国語で発行しています。翻訳は英語の原文に沿い、同じ元の数字を使います。現地の名称や補足が旅行者に必要な場合は、各言語版で説明を1行加えることがあります。</p>
<h2>広告とアフィリエイトリンク</h2>
<p>K-TripKitは無料で、Google AdSenseの広告とKlook・Airaloなどの予約パートナーへのアフィリエイトリンクで運営されています。アフィリエイトリンクには表示を付け、<code>rel="sponsored"</code>を付けて、関連サービスの予約直前の場所にのみ置きます。比較の順序、計算結果、出典の選び方を変えることはありません。記事、ツールの結果、順位を有料で掲載することもありません。</p>
<h2>訂正</h2>
<p>記載の数字が駅やカウンターの表示と違う場合は、その場の表示を優先し、<a href="/{{LANG}}/contact/">お問い合わせ</a>から知らせてください。<a href="/{{LANG}}/about/">このサイトについて</a>、<a href="/{{LANG}}/terms/">利用規約</a>もご覧ください。</p>
""",
        },
    },
    "zh-tw": {
        "common": {"terms": "使用條款", "contact": "聯絡我們", "editorial": "編輯與資料政策"},
        "about": {"body": """
<p>K-TripKit 是給造訪韓國旅客的免費工具與指南——特別是為了 K-POP 演唱會而來的人，免得售票、退稅或末班車任何一件事毀了同一個週末。網站由首爾的獨立團隊 <b>ClayWorks</b> 營運，以 K-TripKit 品牌製作小型而專注的旅遊與理財工具。</p>
<h2>適合誰使用</h2>
<p>自己規劃行程的旅客：看演唱會的人、短期停留的訪客、第一次來韓國，想直接查到票價、退稅級距或末班車的人。提供英文、西班牙文、印尼文、日文、繁體中文、簡體中文與韓文七種語言。不需帳號、不需電子報、不需安裝 App。</p>
<h2>網站提供什麼</h2>
<p>十種在瀏覽器內執行的工具（退稅計算機、售票倒數時鐘、交通卡、計程車卡、緊急電話、韓語數字等），加上有數據依據的指南。所有計算都在你的瀏覽器內完成，輸入的內容不會傳給我們。</p>
<h2>數字如何查核</h2>
<p>每一項票價、退稅級距與時刻表都附上查核日期與官方出處連結：首爾市、韓國觀光公社（VisitKorea）、韓國關稅廳、國稅廳、AREX、國土交通部的公共運輸時刻表資料以及場館營運方。若現場櫃檯與官方公告表不同，頁面會寫出現場數字與確認日期，並列官方數字。規則變動時（例如 2026 年 10 月 1 日的氣候同行卡）會整頁改寫，而不是零散修補。完整原則見<a href="/{{LANG}}/editorial/">編輯與資料政策</a>。</p>
<h2>網站如何維持營運</h2>
<p>K-TripKit 免費使用，經費來自 Google AdSense 廣告，以及 Klook、Airalo 等預訂夥伴的聯盟連結。聯盟連結都有標示並加上 <code>rel="sponsored"</code>，絕不會改變工具結果的排序或數字。詳見<a href="/{{LANG}}/editorial/">編輯與資料政策</a>。</p>
<h2>網站不做什麼</h2>
<p>我們不販售門票、不接受預訂、不辦理退稅。也不儲存你輸入的內容：計算都在瀏覽器內完成。沒有帳號，也沒有電子報。</p>
<h2>發現資訊過時？</h2>
<p>票價與時刻表會變動。若這裡的數字與你看到的不一樣，請以現場為準。歡迎透過<a href="/{{LANG}}/contact/">聯絡我們</a>頁面或<a href="/{{LANG}}/feedback/">回饋表單</a>告訴我們，我們會查核出處後修正頁面。</p>
"""},
        "terms": {
            "title": "使用條款 — K-TripKit",
            "desc": "使用 K-TripKit 的規則：僅提供資訊、不提供預訂、聯盟連結，以及內容變更的處理方式。",
            "h1": "使用條款",
            "body": """
<p class="tiny muted">最後更新：2026 年 12 月 23 日</p>
<p>本條款適用於你使用 K-TripKit（ktripkit.com）時。本網站由 ClayWorks（大韓民國首爾）營運。使用本網站即視為接受本條款；若不同意，請勿使用。</p>
<h2>K-TripKit 是什麼</h2>
<p>K-TripKit 是免費的獨立資訊服務，為在韓國旅行的人提供瀏覽器內計算機、參考卡與指南。它不屬於政府或營運單位的官方服務，也不是售票平台、旅行社、保險或理財顧問。</p>
<h2>僅供資訊參考——當天請以官方公告為準</h2>
<p>票價、退稅級距、時刻表、營業時間與演出日期都會變動。我們會依官方出處查核每一頁並標示查核日期，但無法保證你閱讀時數字仍然相同。若車站標示、售票機或櫃檯與本網站不同，應以營運單位的數字為準。網站內容不構成法律、稅務或理財建議。</p>
<h2>不提供預訂，也沒有帳號</h2>
<p>我們不販售門票、不接受預訂、不處理付款，也不辦理退稅。任何離開 K-TripKit 的購買連結（例如預訂夥伴或官方營運單位）都受該提供者的條款拘束。</p>
<h2>廣告與聯盟連結</h2>
<p>本網站免費，經費來自 Google AdSense 廣告與 Klook、Airalo 等夥伴的聯盟連結。聯盟連結均有標示並加上 <code>rel="sponsored"</code>。你透過連結購買不會多付費用，我們可能獲得佣金。夥伴不能付費改變票價、排序或計算結果。詳見<a href="/{{LANG}}/editorial/">編輯與資料政策</a>。</p>
<h2>合理使用</h2>
<p>你可以為個人、非商業用途使用工具，並分享自己計算結果的連結。請勿以造成網站負擔的方式大量擷取、整篇轉載指南，或將網站用於違法用途。文字、工具、插圖與設計為我們的作品或經授權使用。</p>
<h2>第三方連結與服務</h2>
<p>外部網站連結僅為方便提供。我們不對其內容、可用性或隱私作法負責。</p>
<h2>責任限制</h2>
<p>本網站依現狀提供。在法律允許的範圍內，ClayWorks 對於使用本網站或依賴尚未向營運單位確認的數字所造成的損失不負責任。韓國法律不得限制的權利不受本條款限制。</p>
<h2>變更與準據法</h2>
<p>網站或法令變動時，我們可能更新本條款；上方日期為目前版本。本條款依大韓民國法律解釋，並以首爾法院為管轄法院。問題請<a href="/{{LANG}}/contact/">聯絡我們</a>，或寄信至 <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a>。</p>
""",
        },
        "contact": {
            "title": "聯絡我們 — K-TripKit",
            "desc": "與 K-TripKit 團隊聯絡：糾錯、過時票價、回饋、媒體與合作詢問。Email：hsangwoo84@gmail.com。",
            "h1": "聯絡我們",
            "body": """
<p>K-TripKit 由首爾 ClayWorks 的小型獨立團隊營運。我們會閱讀每一則訊息，並優先回覆錯誤更正。</p>
<h2>最快的聯絡方式</h2>
<ul>
<li><b>Email：</b><a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a></li>
<li><b>回饋表單：</b><a href="/{{LANG}}/feedback/">/{{LANG}}/feedback/</a>——回報錯誤票價、壞掉的工具或遺漏的演出。</li>
</ul>
<p>我們通常在 2 個工作天內回覆（韓國標準時間，UTC+9）。</p>
<h2>回報錯誤</h2>
<p>若頁面上的票價、退稅級距、時刻表或價格與你實際看到的不同，請提供頁面網址、頁面數字、你實際看到的數字，以及（如果有的話）標示或收據的照片。我們會查核官方出處並修正頁面，再記錄更新日期。</p>
<h2>其他詢問</h2>
<p>媒體、合作、翻譯修正與廣告問題都歡迎寄到同一信箱。我們不接受在工具結果或排序中付費置入，詳見<a href="/{{LANG}}/editorial/">編輯與資料政策</a>。</p>
<h2>回覆單位</h2>
<p>ClayWorks · K-TripKit · 大韓民國首爾。隱私相關請求請見<a href="/{{LANG}}/privacy/">隱私權政策</a>。</p>
""",
        },
        "editorial": {
            "title": "編輯與資料政策 — K-TripKit",
            "desc": "K-TripKit 的票價、退稅表與時刻表出自哪裡、多久查核一次，以及廣告與聯盟連結如何處理。",
            "h1": "編輯與資料政策",
            "body": """
<p class="tiny muted">最後更新：2026 年 12 月 23 日</p>
<p>本頁說明 K-TripKit 由誰撰寫、數字來自哪裡、多久查核一次，以及網站如何維持營運。</p>
<h2>責任單位</h2>
<p>K-TripKit 由首爾獨立團隊 ClayWorks 發行。每一頁都在內部製作與審閱；任何內容公開前都會與工具使用的原始數值核對。</p>
<h2>官方出處優先</h2>
<p>票價、退稅級距、時刻表、營業時間與緊急電話取自第一手來源：首爾市、韓國觀光公社（VisitKorea）、韓國關稅廳與國稅廳、AREX、國土交通部的公共運輸時刻表資料、場館營運方，以及各演出的官方售票頁面。每個工具與指南都列出出處連結與查核日期。</p>
<p>若現場櫃檯或機器與公開表不同——例如場館置物櫃價格或計程車跳表——頁面會寫出現場數字與觀察日期，並並列官方數字。</p>
<h2>資料查核週期</h2>
<p>每頁都顯示自己的「查核日期」。變動頻繁的頁面（票價、交通票卡、演出與售票時程、緊急電話）會在每個旅遊季前以及營運單位公布變更時重新檢視。規則改變時，我們會整頁改寫而非逐行修補，並更新日期。透過<a href="/{{LANG}}/contact/">聯絡我們</a>回報的更正，都會先核對出處再修改。</p>
<h2>語言</h2>
<p>工具與指南以英文、西班牙文、印尼文、日文、繁體中文、簡體中文與韓文發布。翻譯依循英文原文並使用相同的底層數字；若當地名稱或提示對旅客重要，各語言版本可能多一行說明。</p>
<h2>廣告與聯盟連結</h2>
<p>K-TripKit 免費使用，經費來自 Google AdSense 廣告與 Klook、Airalo 等預訂夥伴的聯盟連結。聯盟連結都有標示並加上 <code>rel="sponsored"</code>，只出現在訪客即將預訂相關服務的位置。它們絕不影響比較順序、計算金額或出處選擇。我們不接受付費刊登文章、工具結果或排序。</p>
<h2>更正</h2>
<p>若這裡的數字與車站或櫃檯不同，請以現場為準，並透過<a href="/{{LANG}}/contact/">聯絡我們</a>告訴我們。另請參閱<a href="/{{LANG}}/about/">關於本站</a>與<a href="/{{LANG}}/terms/">使用條款</a>。</p>
""",
        },
    },
    "zh-cn": {
        "common": {"terms": "使用条款", "contact": "联系我们", "editorial": "编辑与数据政策"},
        "about": {"body": """
<p>K-TripKit 是面向赴韩游客的免费工具与指南——尤其是为 K-POP 演唱会而来的人，避免抢票、退税或末班车任何一件事毁掉同一个周末。网站由首尔的独立团队 <b>ClayWorks</b> 运营，以 K-TripKit 品牌制作专注的旅行与理财小工具。</p>
<h2>适合谁使用</h2>
<p>自己规划行程的旅行者：看演唱会的人、短期停留的访客、第一次来韩国想直接查到票价、退税级距或末班车的人。提供英文、西班牙文、印尼文、日文、繁体中文、简体中文和韩文七种语言。无需账号、无需订阅邮件、无需安装 App。</p>
<h2>网站提供什么</h2>
<p>十种在浏览器内运行的工具（退税计算器、售票倒计时、交通卡、出租车卡、紧急电话、韩语数字等），以及有数据依据的指南。所有计算都在你的浏览器内完成，输入内容不会发送给我们。</p>
<h2>数字如何核对</h2>
<p>每项票价、退税级距与时刻表都标明核对日期并附官方来源链接：首尔市、韩国观光公社（VisitKorea）、韩国关税厅、国税厅、AREX、国土交通部公共交通时刻表数据以及场馆运营方。若现场柜台与官方公布表不同，页面会写出现场数字与确认日期，并列出官方数字。规则变化时（如 2026 年 10 月 1 日的气候同行卡）会整页重写，而不是零散修补。完整原则见<a href="/{{LANG}}/editorial/">编辑与数据政策</a>。</p>
<h2>网站如何维持运营</h2>
<p>K-TripKit 免费使用，经费来自 Google AdSense 广告以及 Klook、Airalo 等预订伙伴的联盟链接。联盟链接都有标注并加上 <code>rel="sponsored"</code>，绝不会改变工具结果的排序或数字。详情见<a href="/{{LANG}}/editorial/">编辑与数据政策</a>。</p>
<h2>网站不做什么</h2>
<p>我们不售票、不接受预订、不办理退税。也不保存你输入的内容：计算都在浏览器内完成。没有账号，也没有邮件订阅。</p>
<h2>发现信息过时？</h2>
<p>票价与时刻表会变化。若这里的数字与你实际看到的不同，请以现场为准。欢迎通过<a href="/{{LANG}}/contact/">联系我们</a>页面或<a href="/{{LANG}}/feedback/">反馈表单</a>告知，我们会核对来源后更正页面。</p>
"""},
        "terms": {
            "title": "使用条款 — K-TripKit",
            "desc": "使用 K-TripKit 的规则：仅提供信息、不提供预订、联盟链接，以及内容变更的处理方式。",
            "h1": "使用条款",
            "body": """
<p class="tiny muted">最后更新：2026 年 12 月 23 日</p>
<p>本条款适用于你使用 K-TripKit（ktripkit.com）时。本站由 ClayWorks（大韩民国首尔）运营。使用本站即视为接受本条款；如不同意，请勿使用。</p>
<h2>K-TripKit 是什么</h2>
<p>K-TripKit 是免费的独立信息服务，为在韩国旅行的人提供浏览器内计算器、参考卡和指南。它不是政府或运营单位的官方服务，也不是售票平台、旅行社、保险或理财顾问。</p>
<h2>仅供参考——当天请以官方公告为准</h2>
<p>票价、退税级距、时刻表、营业时间和演出日期都会变化。我们会依据官方来源核对每一页并标明核对日期，但无法保证你阅读时数字仍然相同。若车站标牌、售票机或柜台与本站不同，应以运营单位的数字为准。本站内容不构成法律、税务或理财建议。</p>
<h2>不提供预订，也没有账号</h2>
<p>我们不售票、不接受预订、不处理付款，也不办理退税。任何离开 K-TripKit 的购买链接（例如预订伙伴或官方运营单位）均受该提供者的条款约束。</p>
<h2>广告与联盟链接</h2>
<p>本站免费，经费来自 Google AdSense 广告与 Klook、Airalo 等伙伴的联盟链接。联盟链接均有标注并加上 <code>rel="sponsored"</code>。你通过链接购买不会多付费用，我们可能获得佣金。伙伴不能付费改变票价、排序或计算结果。详情见<a href="/{{LANG}}/editorial/">编辑与数据政策</a>。</p>
<h2>合理使用</h2>
<p>你可以为个人、非商业用途使用工具，并分享自己计算结果的链接。请勿以造成网站负担的方式大量抓取、整篇转载指南，或将本站用于违法用途。文字、工具、插图和设计为我们的作品或经授权使用。</p>
<h2>第三方链接与服务</h2>
<p>外部网站链接仅为方便提供。我们不对其内容、可用性或隐私做法负责。</p>
<h2>责任限制</h2>
<p>本站按现状提供。在法律允许的范围内，ClayWorks 对使用本站或依赖尚未向运营单位确认的数字所造成的损失不承担责任。韩国法律不得限制的权利不受本条款限制。</p>
<h2>变更与适用法律</h2>
<p>网站或法律变化时，我们可能更新本条款；上方日期为当前版本。本条款适用大韩民国法律，以首尔法院为管辖法院。问题请<a href="/{{LANG}}/contact/">联系我们</a>，或发送邮件至 <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a>。</p>
""",
        },
        "contact": {
            "title": "联系我们 — K-TripKit",
            "desc": "联系 K-TripKit 团队：纠错、过时票价、反馈、媒体与合作咨询。Email：hsangwoo84@gmail.com。",
            "h1": "联系我们",
            "body": """
<p>K-TripKit 由首尔 ClayWorks 的小型独立团队运营。我们会阅读每一条消息，并优先回复错误更正。</p>
<h2>最快的联系方式</h2>
<ul>
<li><b>Email：</b><a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a></li>
<li><b>反馈表单：</b><a href="/{{LANG}}/feedback/">/{{LANG}}/feedback/</a>——报告错误票价、无法使用的工具或遗漏的演出。</li>
</ul>
<p>我们通常在 2 个工作日内回复（韩国标准时间，UTC+9）。</p>
<h2>报告错误</h2>
<p>若页面的票价、退税级距、时刻表或价格与你实际看到的不同，请提供页面网址、页面数字、你实际看到的数字，以及（如有）标牌或收据的照片。我们会核对官方来源并更正页面，再记录更新日期。</p>
<h2>其他咨询</h2>
<p>媒体、合作、翻译更正与广告问题都欢迎发送到同一邮箱。我们不接受在工具结果或排序中付费置入，详情见<a href="/{{LANG}}/editorial/">编辑与数据政策</a>。</p>
<h2>回复单位</h2>
<p>ClayWorks · K-TripKit · 大韩民国首尔。隐私相关请求请见<a href="/{{LANG}}/privacy/">隐私政策</a>。</p>
""",
        },
        "editorial": {
            "title": "编辑与数据政策 — K-TripKit",
            "desc": "K-TripKit 的票价、退税表和时刻表来自哪里、多久核对一次，以及广告与联盟链接如何处理。",
            "h1": "编辑与数据政策",
            "body": """
<p class="tiny muted">最后更新：2026 年 12 月 23 日</p>
<p>本页说明 K-TripKit 由谁撰写、数字来自哪里、多久核对一次，以及网站如何维持运营。</p>
<h2>责任单位</h2>
<p>K-TripKit 由首尔独立团队 ClayWorks 发布。每一页都在内部制作与审阅；任何内容发布前都会与工具使用的原始数值核对。</p>
<h2>官方来源优先</h2>
<p>票价、退税级距、时刻表、营业时间与紧急电话取自第一手来源：首尔市、韩国观光公社（VisitKorea）、韩国关税厅与国税厅、AREX、国土交通部公共交通时刻表数据、场馆运营方，以及各演出的官方售票页面。每个工具与指南都列出出典链接和核对日期。</p>
<p>若现场柜台或机器与公开表不同——例如场馆储物柜价格或出租车计价器——页面会写出现场数字与观察日期，并并列官方数字。</p>
<h2>数据核对周期</h2>
<p>每页都显示自己的“核对日期”。变化频繁的页面（票价、交通卡、演出与售票日程、紧急电话）会在每个旅游季前以及运营单位公布变更时重新检查。规则变化时，我们会整页重写而非逐行修补，并更新日期。通过<a href="/{{LANG}}/contact/">联系我们</a>报告的更正，都会先核对来源再修改。</p>
<h2>语言</h2>
<p>工具与指南以英文、西班牙文、印尼文、日文、繁体中文、简体中文与韩文发布。翻译遵循英文原文并使用相同的底层数字；若当地名称或提示对旅行者重要，各语言版本可能多一行说明。</p>
<h2>广告与联盟链接</h2>
<p>K-TripKit 免费使用，经费来自 Google AdSense 广告与 Klook、Airalo 等预订伙伴的联盟链接。联盟链接都有标注并加上 <code>rel="sponsored"</code>，只出现在访客即将预订相关服务的位置。它们绝不影响比较顺序、计算金额或来源选择。我们不接受付费刊登文章、工具结果或排序。</p>
<h2>更正</h2>
<p>若这里的数字与车站或柜台不同，请以现场为准，并通过<a href="/{{LANG}}/contact/">联系我们</a>告知。另请参阅<a href="/{{LANG}}/about/">关于本站</a>与<a href="/{{LANG}}/terms/">使用条款</a>。</p>
""",
        },
    },
    "ko": {
        "common": {"terms": "이용약관", "contact": "문의하기", "editorial": "편집·데이터 정책"},
        "about": {"body": """
<p>K-TripKit은 한국을 찾는 여행자 — 특히 K-POP 공연을 보러 오는 사람들을 위한 무료 도구·가이드 모음입니다. 티켓팅, 세금 환급, 막차 중 하나만 어긋나도 주말 전체가 무너질 수 있어서 만들었습니다. 서울의 독립 팀 <b>ClayWorks</b>가 K-TripKit 브랜드로 작은 여행·금융 도구를 운영합니다.</p>
<h2>누구를 위한 사이트인가</h2>
<p>여행을 직접 계획하는 사람을 위한 곳입니다. 공연 관람객, 짧게 머무르는 방문객, 처음 한국에 와서 요금·환급 구간·막차를 바로 확인하고 싶은 사람이 대상입니다. 영어·스페인어·인도네시아어·일본어·번체 중국어·간체 중국어·한국어 7개 언어를 지원합니다. 계정도, 뉴스레터도, 앱 설치도 필요 없습니다.</p>
<h2>사이트가 하는 일</h2>
<p>브라우저에서 돌아가는 도구 10종(세금 환급 계산기, 티켓팅 시계, 교통·택시 카드, 긴급 번호, 한국어 숫자 등)과 숫자에 근거한 가이드를 제공합니다. 계산은 모두 브라우저 안에서 끝나며 입력값은 서버로 보내지 않습니다.</p>
<h2>숫자를 확인하는 방법</h2>
<p>모든 요금·환급 구간·시간표에는 확인일과 공식 출처 링크를 붙입니다. 서울시, 한국관광공사(VisitKorea), 관세청, 국세청, AREX, 국토교통부 대중교통 시간표 데이터, 공연장 운영사를 기준으로 합니다. 현장 매표소·안내판이 공식 표와 다르면 현장 금액과 확인일을 함께 적고 공식 금액을 나란히 표시합니다. 규정이 바뀌면(예: 2026년 10월 1일 기후동행카드) 덧붙이지 않고 페이지를 다시 씁니다. 전체 원칙은 <a href="/{{LANG}}/editorial/">편집·데이터 정책</a>에 있습니다.</p>
<h2>운영비는 어떻게 마련하나</h2>
<p>K-TripKit은 무료입니다. Google AdSense 광고와 Klook·Airalo 등 예약 파트너 제휴 링크로 운영비를 마련합니다. 제휴 링크는 표시와 <code>rel="sponsored"</code>를 붙이며, 비교 순서나 도구의 계산 결과를 바꾸지 않습니다. 자세한 내용은 <a href="/{{LANG}}/editorial/">편집·데이터 정책</a>에 있습니다.</p>
<h2>사이트가 하지 않는 일</h2>
<p>티켓 판매, 예약 대행, 환급 수속은 하지 않습니다. 입력값을 저장하지도 않습니다. 계정과 뉴스레터도 없습니다.</p>
<h2>오래된 정보를 발견했다면</h2>
<p>요금과 시간표는 자주 바뀝니다. 이곳의 숫자가 현장 안내판과 다르면 현장이 맞습니다. <a href="/{{LANG}}/contact/">문의하기</a> 페이지나 <a href="/{{LANG}}/feedback/">의견 보내기</a>로 알려 주시면 출처를 확인해 고치고 수정일을 남깁니다.</p>
"""},
        "terms": {
            "title": "이용약관 — K-TripKit",
            "desc": "K-TripKit 이용 규칙: 정보 제공 목적, 예약 대행 없음, 제휴 링크, 변경 사항 처리 방식.",
            "h1": "이용약관",
            "body": """
<p class="tiny muted">최종 수정: 2026년 12월 23일</p>
<p>이 약관은 ClayWorks(대한민국 서울)가 운영하는 K-TripKit(ktripkit.com)을 이용할 때 적용됩니다. 사이트를 이용하면 본 약관에 동의한 것으로 봅니다. 동의하지 않으면 이용을 삼가 주세요.</p>
<h2>K-TripKit은 무엇인가</h2>
<p>K-TripKit은 한국을 여행하는 사람을 위한 무료 독립 정보 서비스입니다. 브라우저에서 돌아가는 계산기, 참고 카드, 가이드를 제공합니다. 정부나 운영기관의 공식 서비스가 아니며, 티켓 판매처·여행사·보험사·금융자문이 아닙니다.</p>
<h2>정보 제공 목적 — 당일에는 현장 안내 확인</h2>
<p>요금, 환급 구간, 시간표, 운영시간, 공연 일정은 바뀝니다. 사이트는 공식 출처로 페이지를 확인하고 확인일을 적지만, 읽는 시점에도 같은 숫자라고 보장하지는 않습니다. 역 안내판, 발매기, 매표소의 금액이 다르면 운영기관의 금액이 우선합니다. 사이트 내용은 법률·세무·금융 자문이 아닙니다.</p>
<h2>예약 대행과 계정은 없습니다</h2>
<p>티켓 판매, 예약 접수, 결제, 환급 수속을 하지 않습니다. K-TripKit에서 외부로 나가는 구매 링크(제휴 파트너, 공식 운영기관 등)에는 그 제공자의 약관이 적용됩니다.</p>
<h2>광고와 제휴 링크</h2>
<p>사이트는 무료이며 Google AdSense 광고와 Klook·Airalo 등 파트너 제휴 링크로 운영됩니다. 제휴 링크는 표시를 달고 <code>rel="sponsored"</code>를 붙입니다. 링크를 통해 구매해도 이용자에게 추가 비용은 없고, 저희가 수수료를 받을 수 있습니다. 파트너가 요금·순위·계산 결과를 바꾸는 대가로 돈을 주지는 않습니다. 자세한 내용은 <a href="/{{LANG}}/editorial/">편집·데이터 정책</a>을 보세요.</p>
<h2>이용 방법</h2>
<p>도구 이용과 자신의 결과 공유 링크 생성은 개인적·비영리 목적으로 자유롭게 할 수 있습니다. 사이트에 부담을 주는 대량 수집, 가이드 통째 복제, 불법적 이용은 금지합니다. 글, 도구, 그림, 디자인은 저희 제작물이거나 허락을 받아 씁니다.</p>
<h2>외부 링크와 서비스</h2>
<p>외부 사이트 링크는 편의를 위해 제공합니다. 그 내용, 접속 가능성, 개인정보 처리에는 책임을 지지 않습니다.</p>
<h2>책임의 한계</h2>
<p>사이트는 있는 그대로 제공됩니다. 법이 허용하는 범위에서 ClayWorks는 사이트 이용 또는 운영기관 확인 전 숫자에 기대어 생긴 손해에 대해 책임을 지지 않습니다. 한국법상 제한할 수 없는 권리는 이 약관으로 제한되지 않습니다.</p>
<h2>변경과 준거법</h2>
<p>사이트나 법령이 바뀌면 약관을 갱신할 수 있으며, 위 날짜가 현재 버전을 보여 줍니다. 본 약관은 대한민국 법률에 따르고 서울 법원을 관할로 합니다. 문의: <a href="/{{LANG}}/contact/">문의하기</a> 또는 <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a>.</p>
""",
        },
        "contact": {
            "title": "문의하기 — K-TripKit",
            "desc": "K-TripKit 팀에 연락하기: 오류 제보, 오래된 요금, 의견, 취재·제휴 문의. 이메일 hsangwoo84@gmail.com.",
            "h1": "문의하기",
            "body": """
<p>K-TripKit은 서울 ClayWorks의 작은 독립 팀이 운영합니다. 모든 메시지를 읽고 오류 정정을 먼저 답합니다.</p>
<h2>가장 빠른 연락처</h2>
<ul>
<li><b>이메일:</b> <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a></li>
<li><b>의견 양식:</b> <a href="/{{LANG}}/feedback/">/{{LANG}}/feedback/</a> — 잘못된 요금, 동작하지 않는 도구, 빠진 공연 제보.</li>
</ul>
<p>보통 2영업일 이내(한국 표준시, UTC+9)에 답합니다.</p>
<h2>오류 제보</h2>
<p>페이지의 요금·환급 구간·시간표·가격이 실제로 본 것과 다르면 페이지 주소, 페이지에 적힌 숫자, 실제로 본 숫자, 가능하면 안내판이나 영수증 사진을 보내 주세요. 공식 출처로 확인해 고치고 수정일을 남깁니다.</p>
<h2>그 밖의 문의</h2>
<p>취재, 제휴, 번역 정정, 광고 문의도 같은 주소로 받습니다. 도구 결과나 순위에 유료 게재를 받지 않습니다. <a href="/{{LANG}}/editorial/">편집·데이터 정책</a>을 보세요.</p>
<h2>답변 주체</h2>
<p>ClayWorks · K-TripKit · 대한민국 서울. 개인정보 관련 요청은 <a href="/{{LANG}}/privacy/">개인정보처리방침</a>을 확인해 주세요.</p>
""",
        },
        "editorial": {
            "title": "편집·데이터 정책 — K-TripKit",
            "desc": "K-TripKit의 요금·환급표·시간표 출처, 확인 주기, 광고와 제휴 링크 처리 방식.",
            "h1": "편집·데이터 정책",
            "body": """
<p class="tiny muted">최종 수정: 2026년 12월 23일</p>
<p>이 페이지는 K-TripKit을 누가 쓰고, 숫자가 어디서 오며, 얼마나 자주 확인하고, 운영비를 어떻게 마련하는지 설명합니다.</p>
<h2>책임 주체</h2>
<p>K-TripKit은 서울의 독립 팀 ClayWorks가 발행합니다. 모든 페이지를 내부에서 작성·검토하며, 도구가 쓰는 원래 값을 대조하지 않고 공개하는 내용은 없습니다.</p>
<h2>공식 출처 우선</h2>
<p>요금, 환급 구간, 시간표, 운영시간, 긴급 번호는 1차 출처에서 가져옵니다. 서울시, 한국관광공사(VisitKorea), 관세청·국세청, AREX, 국토교통부 대중교통 시간표 데이터, 공연장 운영사, 각 공연의 공식 예매 페이지입니다. 도구와 가이드에는 출처 링크와 확인일을 적습니다.</p>
<p>현장 매표소·기기 표시가 공개 표와 다르면(공연장 물품보관함 요금, 택시 미터기 등) 현장 금액과 확인일을 적고 공식 금액도 함께 표시합니다.</p>
<h2>데이터 확인 주기</h2>
<p>각 페이지에는 자체 '확인일'이 있습니다. 변경이 잦은 페이지(요금, 교통 패스, 공연·티켓 일정, 긴급 번호)는 여행 시즌 전과 운영기관이 변경을 발표할 때마다 다시 봅니다. 규정이 바뀌면 줄을 덧붙이지 않고 페이지를 다시 쓰고 날짜를 갱신합니다. <a href="/{{LANG}}/contact/">문의하기</a>로 들어온 정정은 출처를 확인한 뒤 반영합니다.</p>
<h2>언어</h2>
<p>도구와 가이드는 영어, 스페인어, 인도네시아어, 일본어, 번체 중국어, 간체 중국어, 한국어로 발행합니다. 번역은 영어 원문을 따르고 같은 원래 숫자를 씁니다. 현지 명칭이나 안내가 여행자에게 중요하면 각 언어판에 설명을 한 줄 더할 수 있습니다.</p>
<h2>광고와 제휴 링크</h2>
<p>K-TripKit은 무료이며 Google AdSense 광고와 Klook·Airalo 등 예약 파트너 제휴 링크로 운영됩니다. 제휴 링크에는 표시를 달고 <code>rel="sponsored"</code>를 붙이며, 관련 서비스를 예약하기 직전 위치에만 둡니다. 비교 순서, 계산 금액, 출처 선택을 바꾸지 않습니다. 기사, 도구 결과, 순위를 유료로 게재하지도 않습니다.</p>
<h2>정정</h2>
<p>이곳 숫자가 역이나 매표소와 다르면 현장을 기준으로 삼고 <a href="/{{LANG}}/contact/">문의하기</a>로 알려 주세요. <a href="/{{LANG}}/about/">소개</a>와 <a href="/{{LANG}}/terms/">이용약관</a>도 함께 보세요.</p>
""",
        },
    },
}
