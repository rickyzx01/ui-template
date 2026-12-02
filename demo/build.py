# Demo dashboard for checking the template. Run: python3 demo/build.py  -> demo/index.html (self-contained)
import random, math
random.seed(7)
import os
HERE=os.path.dirname(os.path.abspath(__file__))
css=open(os.path.join(HERE,"..","bundle.css")).read()  # the template, untouched

I={ # simple stroke icons
"grid":'<rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/>',
"ticket":'<path d="M4 7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v2a2 2 0 0 0 0 6v2a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-2a2 2 0 0 0 0-6z"/><path d="M14 5v14" stroke-dasharray="2 2"/>',
"users":'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.5a5 5 0 0 1 5.5 5"/>',
"chart":'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
"book":'<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>',
"gear":'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
"search":'<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/>',
"bell":'<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
"plus":'<path d="M12 5v14M5 12h14"/>',
"more":'<circle cx="5" cy="12" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="19" cy="12" r="1.2"/>',
"filter":'<path d="M4 6h16M7 12h10M10 18h4"/>',
"send":'<path d="M5 12h13M13 6l6 6-6 6"/>',
"cal":'<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
"down":'<path d="m7 10 5 5 5-5"/>',
"sort":'<path d="M8 4v16M4 8l4-4 4 4M16 20V4M12 16l4 4 4-4"/>',
"spark":'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
}
def ic(n,s=18): return f'<svg class="ic" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'

# ---------- data ----------
cats={"不具合":20,"請求":55,"契約":262,"質問":150,"要望":305}
names=["佐藤","田中","鈴木","高橋","伊藤","渡辺"]
subjects=[("ログイン後に画面が真っ白になる","不具合","高"),("請求書の宛名を変更したい","請求","低"),("CSV出力で日本語が文字化けする","不具合","中"),("年間プランへの切り替え","契約","中"),("APIのレート上限を引き上げたい","契約","中"),("通知メールが届かない","不具合","高"),("ダッシュボードの共有方法","質問","低"),("SAMLでのログイン設定","質問","中"),("画像のアップロードが途中で止まる","不具合","中"),("領収書を再発行してほしい","請求","低"),("二段階認証を解除したい","質問","高"),("過去データの一括移行","要望","中"),("ダークモードの切り替えを追加してほしい","要望","低"),("支払い方法をカードから振込に","請求","中"),("チームメンバーの上限について","契約","低"),("検索結果が古いまま更新されない","不具合","高"),("Slack連携が切れる","不具合","中"),("請求金額が二重になっている","請求","高"),("退会後のデータの扱い","質問","低"),("レポートのPDF出力","要望","低"),("権限設定が反映されない","不具合","中"),("見積書がほしい","契約","低")]
status=[("未対応",20),("対応中",262),("返信待ち",55),("解決済み",150)]
rows=[]
for i,(sj,c,p) in enumerate(subjects):
  st=status[[0,1,1,2,0,1,3,2,0,3,1,2,3,1,3,0,1,0,3,3,2,1][i]]
  who=names[i%6] if st[0]!="未対応" or i%3 else "—"
  mins=[3,9,14,22,31,47,58,72,95,120,140,180,210,260,300,360,420,480,540,600,700,800][i]
  t=f"{mins}分前" if mins<60 else f"{mins//60}時間前"
  sel=" is-sel" if i in (1,4,9) else ""
  chk="checked" if sel else ""
  rows.append(f'''<div class="tr{sel}" role="row"><label class="tmp-check tmp"><input type="checkbox" {chk}><span></span></label><span class="mono text-sub c-id">#{4821-i}</span><span class="subj">{sj}</span><span class="c-type"><span class="tmp-tag tmp" style="--th:{cats[c]}">{c}</span></span><span class="pri p{p} c-pri">{p}</span><span class="who c-who">{who}</span><span class="st" style="--th:{st[1]}"><i></i>{st[0]}</span><span class="text-sub num c-time">{t}</span></div>''')
rows="".join(rows)

# chart (14 days, two series)
days=list(range(5,19))
recv=[62,58,71,66,80,54,49,75,83,77,91,88,70,96]
solv=[55,60,63,64,70,58,51,66,72,79,80,84,76,82]
W,H,P=640,250,28
mx=110
def pts(v): return [(P+i*(W-P-8)/(len(v)-1), H-24-(x/mx)*(H-44)) for i,x in enumerate(v)]
def path(v):
  p=pts(v); return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in p)
def area(v):
  p=pts(v); return path(v)+f" L{p[-1][0]:.1f},{H-24} L{p[0][0]:.1f},{H-24} Z"
grid="".join(f'<line x1="{P}" x2="{W-8}" y1="{H-24-(g/mx)*(H-44):.1f}" y2="{H-24-(g/mx)*(H-44):.1f}"/><text x="{P-8}" y="{H-24-(g/mx)*(H-44)+4:.1f}" text-anchor="end">{g}</text>' for g in (0,25,50,75,100))
xl="".join(f'<text x="{x:.1f}" y="{H-6}" text-anchor="middle">11/{d}</text>' for (x,_),d in zip(pts(recv),days) if d%2==1)
lx,ly=pts(recv)[-1]
chart=f'''<svg viewBox="0 0 {W} {H}" class="chart tmp">

<g class="grid">{grid}</g><g class="xl">{xl}</g>
<path d="{area(recv)}" fill="url(#ga)"/>
<path d="{path(solv)}" class="l2"/><path d="{path(recv)}" class="l1"/>
<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4" class="dot"/></svg>'''

def spark(v,up=True):
  w,h=120,32; m=max(v); n=min(v)
  p=" ".join(f"{i*w/(len(v)-1):.1f},{h-3-(x-n)/(m-n)*(h-6):.1f}" for i,x in enumerate(v))
  return f'<svg class="spark tmp" viewBox="0 0 {w} {h}" preserveAspectRatio="none"><polyline points="{p}"/></svg>'

kpis=[("未対応のチケット","23","件","+5","昨日より","bad",[14,16,15,19,18,21,23]),
      ("今日解決","41","件","+8","昨日より","good",[28,30,33,31,35,33,41]),
      ("初回返信までの平均","18","分","−3分","先週より","good",[26,24,25,22,21,20,18]),
      ("満足度","4.6","/ 5","±0","先週より","",[4.4,4.5,4.5,4.6,4.5,4.6,4.6])]
kp="".join(f'''<div class="kpi tmp"><div class="text-sub">{a}</div><div class="kv"><span class="big">{b}</span><span class="unit">{c}</span>{spark(v)}</div><div class="kfoot"><span class="delta {cl}">{d}</span><span class="text-sub">{e}</span></div></div>''' for a,b,c,d,e,cl,v in kpis)

nav=[("grid","ダッシュボード",True,""),("ticket","チケット",False,"23"),("users","顧客",False,""),("chart","レポート",False,""),("book","ナレッジ",False,"")]
navh="".join(f'<a class="nav tmp{" is-cur" if on else ""}" href="#">{ic(i)}<span>{t}</span>{f"<b>{n}</b>" if n else ""}</a>' for i,t,on,n in nav)

team=[("佐藤","4件対応中",True),("田中","3件対応中",True),("鈴木","2件対応中",True),("高橋","休憩中",False),("伊藤","3件対応中",True),("渡辺","オフライン",False)]

# ================= more sample screens (different layouts and widths) =================
def field(label, ph, val=""):
  v=f' value="{val}"' if val else ""
  return f'<label class="pf"><span class="text-sub">{label}</span><span class="tmp-field tmp"><input placeholder="{ph}"{v}></span></label>'
def toggle(label, sub, on):
  return f'<div class="prow"><div class="lines" style="flex:1"><span>{label}</span><span class="text-sub">{sub}</span></div><label class="tmp-toggle tmp"><input type="checkbox" {"checked" if on else ""}><span></span></label></div>'

# --- inbox: three panes ---
mails=[("佐藤 健","請求書の宛名変更について","先日お送りいただいた請求書の宛名を、部署名入りに変更していただけますでしょうか。","10:42",True,"請求",55),
 ("GitHub","[helpline] CI が失敗しました","main ブランチのビルドが失敗しました。テスト 3 件が落ちています。","10:15",True,"",0),
 ("田中 美咲","来週の定例の議題","来週の定例で、問い合わせ件数の増加について 15 分ほど時間をいただけますか。","9:58",False,"社内",262),
 ("Stripe","11月分の支払いが完了しました","ご利用ありがとうございます。11月分のお支払いを受け付けました。","9:30",False,"",0),
 ("鈴木 一郎","Re: Slack 連携の不具合","再現手順を共有します。通知の設定を変えたあとに連携が切れるようです。","昨日",False,"不具合",20),
 ("高橋 翔","採用面接の日程","候補者との面接日程を調整させてください。来週火曜か水曜はいかがでしょうか。","昨日",False,"社内",262),
 ("Notion","今週のまとめ","あなたのワークスペースで今週更新されたページは 23 件です。","月曜",False,"",0),
 ("伊藤 真","年間プランのお見積もり","年間プランへの切り替えを検討しています。20 名分のお見積もりをお願いできますか。","月曜",False,"商談",150)]
mrows="".join(f'''<div class="mrow{' is-sel' if i==0 else ''}{' unread' if u else ''}"><div class="mtop"><span class="mfrom">{f}</span><span class="text-sub">{t}</span></div><div class="msubj">{s}</div><div class="text-sub mprev">{p}</div>{f'<span class="tmp-tag tmp" style="--th:{h}">{tag}</span>' if tag else ''}</div>''' for i,(f,s,p,t,u,tag,h) in enumerate(mails))
folders=[("受信箱","12",True),("スター付き","",False),("送信済み","",False),("下書き","2",False),("アーカイブ","",False)]
fl="".join(f'<a class="nav{" is-cur" if c else ""}" href="#"><span>{n}</span>{f"<b>{k}</b>" if k else ""}</a>' for n,k,c in folders)
INBOX=f'''<div class="pg pg-inbox">
 <section class="region role-gray ib-folders"><div class="brand"><span class="logo"></span>Mail</div><button class="btn-fill" style="width:100%">新規作成</button><div style="height:12px"></div>{fl}<div class="sep"></div><div class="text-sub" style="padding:0 12px 4px">ラベル</div>{''.join(f'<a class="nav" href="#"><span class="st" style="--th:{h}"><i></i>{n}</span></a>' for n,h in [("請求",55),("社内",262),("不具合",20),("商談",150)])}</section>
 <section class="region role-blue ib-list"><div class="bar-top"><div class="bar"><span class="region-title">受信箱</span><span class="text-sub">12件の未読</span><span class="grow"></span><button class="btn-icon" aria-label="更新">{ic("sort")}</button></div><div class="bar" style="margin-top:8px"><label class="tmp-field tmp">{ic("search",16)}<input placeholder="メールを検索"></label></div><div class="bar" style="margin-top:8px"><button class="chip is-on">すべて</button><button class="chip">未読</button><button class="chip">スター付き</button></div></div><div class="region-scroll">{mrows}</div></section>
 <section class="region role-green ib-read"><div class="bar-top"><div class="bar"><button class="btn-icon" aria-label="アーカイブ">{ic("book")}</button><button class="btn-icon" aria-label="その他">{ic("more")}</button><span class="grow"></span><span class="text-sub">1 / 12</span></div></div>
  <div class="region-scroll"><h2 class="rd-subj">請求書の宛名変更について</h2><div class="rd-meta"><span class="av">佐</span><div class="lines" style="flex:1"><span>佐藤 健 <span class="text-sub">&lt;k.sato@example.co.jp&gt;</span></span><span class="text-sub">宛先：support@helpline.jp　今日 10:42</span></div></div>
  <div class="rd-body"><p>いつもお世話になっております。株式会社サンプルの佐藤です。</p><p>先日お送りいただいた11月分の請求書について、宛名を「株式会社サンプル 経理部」に変更していただくことは可能でしょうか。社内の経費精算の都合で、部署名まで入っている必要があるとのことでした。</p><p>お手数ですが、再発行いただけますと幸いです。あわせて、来月以降の請求書も同じ宛名にしていただけると助かります。</p><p>どうぞよろしくお願いいたします。</p><p class="text-sub">――<br>株式会社サンプル 経理部<br>佐藤 健</p></div></div>
  <div class="bar-bottom"><div class="bar"><button class="btn">転送</button><button class="btn">あとで</button><span class="grow"></span><button class="btn-fill">返信する</button></div></div></section>
</div>'''

# --- settings: one long window with big sections ---
SETTINGS=f'''<div class="pg pg-settings"><div class="st-wrap">
 <div class="header"><h1>設定</h1></div>
 <section class="region role-gray">
  <div class="sec"><div class="region-title">アカウント</div>
   <div class="pgrid">{field("名前","名前","村上 彩")}{field("メールアドレス","メール","aya.murakami@helpline.jp")}{field("役職","役職","サポートリーダー")}{field("電話番号","090-0000-0000")}</div></div>
  <div class="sec"><div class="region-title">通知</div>{toggle("新しいチケット","担当になったときに通知する",True)}{toggle("返信期限","期限の1時間前に通知する",True)}{toggle("週のまとめ","毎週月曜の朝にメールで送る",False)}{toggle("AIの提案","似た問い合わせが増えたときに知らせる",True)}</div>
  <div class="sec"><div class="region-title">表示</div><div class="bar"><span style="width:120px">テーマ</span><button class="tab is-on">ダーク</button><button class="tab">ライト</button><button class="tab">システムに合わせる</button></div><div class="bar" style="margin-top:12px"><span style="width:120px">文字の大きさ</span><button class="tab">小</button><button class="tab is-on">中</button><button class="tab">大</button></div></div>
  <div class="sec"><div class="bar"><span class="grow"></span><button class="btn">キャンセル</button><button class="btn-fill">保存する</button></div></div>
 </section>
 <section class="region role-red"><div class="region-title">危険な操作</div><div class="prow" style="margin-top:8px"><div class="lines" style="flex:1"><span>ワークスペースを削除</span><span class="text-sub">すべてのチケットと顧客情報が消えます。元に戻せません。</span></div><button class="btn-fill">削除する</button></div></section>
</div></div>'''

# --- kanban: many columns, scrolls sideways ---
cols=[("未着手","gray",["ダークモードの切り替え","PDF出力のレイアウト崩れ","権限一覧の文言見直し"]),("進行中","blue",["Slack連携の再接続","検索インデックスの更新","CSV出力の文字コード","請求書の宛名項目"]),("レビュー","purple",["二段階認証の解除フロー","通知メールのテンプレート"]),("止まっている","red",["SAML設定（先方の返事待ち）"]),("完了","green",["ログイン後の白画面","画像アップロードの中断","レート上限の引き上げ","過去データの移行"])]
who=["佐藤","田中","鈴木","高橋","伊藤"]
kb="".join(f'''<section class="region role-{r} kcol"><div class="bar"><span class="region-title">{n}</span><span class="text-sub">{len(cs)}</span><span class="grow"></span><button class="btn-icon" aria-label="追加">{ic("plus")}</button></div><div class="kcards">{''.join(f'<div class="kcard tmp"><div>{c}</div><div class="bar"><span class="text-sub">#{4700+i*7+j}</span><span class="grow"></span><span class="av sm">{who[(i+j)%5][0]}</span></div></div>' for j,c in enumerate(cs))}</div></section>''' for i,(n,r,cs) in enumerate(cols))
KANBAN=f'''<div class="pg pg-kanban"><div class="header"><h1>開発ボード</h1><button class="btn">スプリント 24 {ic("down",16)}</button><span class="grow"></span><button class="btn">絞り込み</button><button class="btn-fill" style="--h:262;--button-chroma:.16">タスクを追加</button></div><div class="kb">{kb}</div></div>'''

# --- chat: conversation list / chat / side info ---
convs=[("ログイン不具合の調査","5分前",True),("請求書の宛名変更","1時間前",False),("週次レポートの下書き","昨日",False),("新人向けFAQの整理","昨日",False),("Slack連携の再現手順","月曜",False),("年間プランの見積もり","先週",False)]
cl="".join(f'<a class="nav{" is-cur" if c else ""}" href="#" style="height:auto;padding:10px 12px"><span class="lines" style="flex:1"><span>{n}</span><span class="text-sub">{t}</span></span></a>' for n,t,c in convs)
CHAT=f'''<div class="pg pg-chat">
 <section class="region role-gray ch-list"><div class="bar" style="margin-bottom:12px"><span class="region-title">会話</span><span class="grow"></span><button class="btn-icon" aria-label="新しい会話">{ic("plus")}</button></div>{cl}</section>
 <section class="region role-purple ch-main"><div class="bar-top"><div class="bar"><span class="region-title">ログイン不具合の調査</span><span class="grow"></span><button class="tab is-on">チャット</button><button class="tab">メモ</button></div></div>
  <div class="region-scroll"><div class="chcol">
   <div class="msg"><span class="text-sub">あなた　15:30</span><div class="me" style="align-self:flex-start">今朝からログイン後に白い画面になるって問い合わせが増えてる。原因の見当をつけたい</div></div>
   <div class="msg"><span class="text-sub">AI　15:31</span><p>昨日 22時のリリース以降に集中しています。問い合わせ 14 件のうち 12 件が Safari で、共通して「認証トークンの更新に失敗」というエラーが出ています。</p><p>リリースで変わった認証まわりの変更は 2 つです。</p><ol><li>セッションの保存先を Cookie から localStorage に移した</li><li>トークンの更新間隔を 15 分から 5 分に短くした</li></ol><p>Safari は条件によって localStorage を消すことがあるので、1 つ目が原因の可能性が高いです。</p></div>
   <div class="msg"><span class="text-sub">あなた　15:33</span><div class="me" style="align-self:flex-start">回避策は？お客さんにすぐ案内できるもの</div></div>
   <div class="msg"><span class="text-sub">AI　15:34</span><p>すぐ案内できるのは次の 2 つです。</p><ul><li>Chrome など Safari 以外のブラウザでログインする</li><li>Safari の「サイト越えトラッキングを防ぐ」を一時的に切る</li></ul><p>2 つ目は設定変更をお願いすることになるので、まずは 1 つ目を案内するのがおすすめです。</p></div>
  </div></div>
  <div class="bar-bottom"><div class="bar"><label class="tmp-field tmp"><input placeholder="メッセージを入力"></label><button class="btn-fill" aria-label="送信">{ic("send")}</button></div></div></section>
 <section class="region role-sky ch-side"><div class="region-title">関連するもの</div><div class="text-sub" style="margin:16px 0 4px">チケット</div>{''.join(f'<a class="cite-row" href="#"><span class="text-sub mono">#{n}</span><span>{t}</span></a>' for n,t in [(4821,"ログイン後に画面が真っ白になる"),(4815,"検索結果が古いまま"),(4806,"権限設定が反映されない")])}<div class="text-sub" style="margin:16px 0 4px">リリース</div><a class="cite-row" href="#"><span class="text-sub mono">v2.14</span><span>11月17日 22:00 認証まわりの変更</span></a><div class="text-sub" style="margin:16px 0 4px">担当</div><div class="team"><span class="av">鈴</span><div class="lines"><span>鈴木 一郎</span><span class="text-sub">認証まわり</span></div></div></section>
</div>'''

# --- editor: toolbar + outline / document / comments ---
EDITOR=f'''<div class="pg pg-editor">
 <div class="header ed-tools"><h1>FAQの整理</h1><span class="text-sub">保存済み</span><span class="grow"></span><button class="btn-icon" aria-label="元に戻す">{ic("sort")}</button><button class="btn-icon" aria-label="検索">{ic("search")}</button><button class="btn">共有</button><button class="btn-fill" style="--h:150;--button-chroma:.16">公開する</button></div>
 <section class="region role-gray ed-outline"><div class="region-title">目次</div>{''.join(f'<a class="nav{" is-cur" if i==1 else ""}" href="#" style="height:32px"><span>{t}</span></a>' for i,t in enumerate(["はじめに","ログインできない","請求・支払い","データの移行","よくある間違い"]))}</section>
 <section class="region role-blue ed-doc"><div class="region-scroll"><article class="doc"><h2>ログインできない</h2><p class="text-sub">最終更新：村上 彩　11月18日</p><p>ログインできない問い合わせは、原因がいくつかに分かれます。まずはお客さまの状況を確かめて、下のどれに当たるかを切り分けてください。</p><h3>パスワードを忘れた</h3><p>ログイン画面の「パスワードを忘れた場合」から再設定のメールを送れます。メールが届かない場合は、迷惑メールフォルダと、登録しているアドレスが合っているかを確認してもらいます。</p><h3>ログイン後に画面が真っ白になる</h3><p>11月17日のリリース以降、Safari で起きています。修正までの間は、Chrome などほかのブラウザでのログインを案内してください。</p><h3>二段階認証のコードが届かない</h3><p>端末の時刻がずれているとコードが合わないことがあります。端末の時刻を自動設定にしてもらってから、もう一度試してもらいます。</p></article></div></section>
 <section class="region role-yellow ed-comments"><div class="region-title">コメント</div>{''.join(f'<div class="cm"><div class="bar"><span class="av sm">{a[0]}</span><span>{a}</span><span class="grow"></span><span class="text-sub">{t}</span></div><p>{c}</p></div>' for a,t,c in [("田中","10分前","Safariの件、修正予定日も書いておくと問い合わせが減りそうです"),("鈴木","1時間前","二段階認証のところ、Androidの設定手順も足したいです"),("村上","昨日","目次の順番を問い合わせの多い順に並べ替えました")])}<div class="bar" style="margin-top:12px"><label class="tmp-field tmp"><input placeholder="コメントを追加"></label></div></section>
</div>'''

# --- phone width ---
PHONE=f'''<div class="pg pg-phone"><div class="phone">
 <div class="header" style="padding:8px 4px"><h1 style="font-size:20px">チケット</h1><span class="grow"></span><button class="btn-icon" aria-label="検索">{ic("search")}</button></div>
 <div class="bar" style="padding:0 4px 12px;flex-wrap:nowrap;overflow:auto"><button class="chip is-on">すべて</button><button class="chip">未対応</button><button class="chip">自分</button><button class="chip">高</button></div>
 <section class="region role-blue ph-list"><div class="region-scroll">{''.join(f'<div class="mrow"><div class="mtop"><span class="mfrom">#{4821-i}</span><span class="text-sub">{t}</span></div><div class="msubj">{sj}</div><div class="bar" style="margin-top:4px"><span class="tmp-tag tmp" style="--th:{cats[c]}">{c}</span><span class="st" style="--th:20"><i></i>未対応</span></div></div>' for i,((sj,c,p),t) in enumerate(zip(subjects[:7],["3分前","9分前","14分前","22分前","31分前","47分前","58分前"])))}</div></section>
 <div class="bar" style="padding:12px 4px 0"><button class="btn" style="flex:1">絞り込み</button><button class="btn-fill" style="flex:1">新規作成</button></div>
</div></div>'''

PAGES=INBOX+SETTINGS+KANBAN+CHAT+EDITOR+PHONE
PAGECSS='''
/* ---- more sample screens ---- */
.pg{display:none;box-sizing:border-box;padding:16px;gap:16px}
body[data-page="inbox"] .pg-inbox,body[data-page="settings"] .pg-settings,body[data-page="kanban"] .pg-kanban,body[data-page="chat"] .pg-chat,body[data-page="editor"] .pg-editor,body[data-page="phone"] .pg-phone{display:grid}
body:not([data-page="dash"]) #app{display:none}
.pg .header{grid-column:1 / -1}
.pg .nav{display:flex;align-items:center;gap:12px;height:36px;padding:0 12px;color:var(--text-body);text-decoration:none}
.pg .nav.is-cur{background:rgba(255,255,255,.1);color:var(--text-primary)}
.pg .nav b{margin-left:auto;font-weight:400;font-size:12px;color:var(--text-sub)}
.pg .sep{height:1px;background:rgba(255,255,255,.08);margin:12px 8px}
.av.sm{width:22px;height:22px;font-size:11px}
/* inbox */
.pg-inbox{grid-template-columns:220px minmax(280px,380px) minmax(0,1fr);height:100vh}
.ib-folders{display:flex;flex-direction:column;gap:2px;min-height:0}
.ib-list,.ib-read{padding:0;display:flex;flex-direction:column;min-height:0}
.ib-list .region-scroll,.ib-read .region-scroll{flex:1;min-height:0}
.ib-read .region-scroll{padding:0 var(--space-window) var(--space-window)}
.mrow{margin:0 var(--space-window);padding:12px 8px;cursor:pointer;display:flex;flex-direction:column;gap:2px;align-items:flex-start}
.mrow+.mrow{box-shadow:0 -1px 0 rgba(255,255,255,.07)}
.mrow.is-sel{background:rgba(255,255,255,.07)}
.mtop{display:flex;justify-content:space-between;gap:8px;width:100%}
.mfrom{color:var(--text-primary)} .unread .mfrom,.unread .msubj{font-weight:700}
.msubj{color:var(--text-primary)} .mprev{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.rd-subj{margin:8px 0 16px;font-size:22px;color:var(--text-primary)}
.rd-meta{display:flex;gap:12px;align-items:center;margin-bottom:16px}
.rd-body{max-width:680px} .rd-body p{margin:0 0 16px}
@media (max-width:1100px){.pg-inbox{grid-template-columns:minmax(260px,340px) minmax(0,1fr)} .ib-folders{display:none}}
@media (max-width:760px){.pg-inbox{grid-template-columns:1fr;height:auto} .ib-read{display:none} .ib-list{height:80vh}}
/* settings */
.pg-settings{justify-items:center;grid-template-columns:minmax(0,1fr)}
.st-wrap{width:100%;max-width:760px;display:flex;flex-direction:column;gap:16px}
.st-wrap .header{display:flex;align-items:center;gap:8px}
.sec+.sec{margin-top:32px}
.pgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:16px}
.pf{display:flex;flex-direction:column;gap:4px} .pf .tmp-field{flex:none}
.prow{display:flex;align-items:center;gap:16px;padding:12px 0}
.prow+.prow{box-shadow:0 -1px 0 rgba(255,255,255,.07)}
/* kanban */
.pg-kanban{grid-template-columns:minmax(0,1fr);grid-template-rows:auto minmax(0,1fr);height:100vh}
.pg-kanban .header{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.kb{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(260px,1fr);gap:16px;overflow-x:auto;min-height:0;align-items:start}
.kcol{display:flex;flex-direction:column;gap:12px;max-height:100%;min-height:0}
.kcards{display:flex;flex-direction:column;gap:8px;overflow:auto}
.kcard{padding:12px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);display:flex;flex-direction:column;gap:8px;color:var(--text-primary)}
/* chat */
.pg-chat{grid-template-columns:260px minmax(0,1fr) 300px;height:100vh}
.ch-list{display:flex;flex-direction:column;gap:2px;overflow:auto;min-height:0}
.ch-main{padding:0;display:flex;flex-direction:column;min-height:0}
.ch-main .region-scroll{flex:1;min-height:0;padding:0 var(--space-window)}
.chcol{max-width:720px;margin:0 auto;display:flex;flex-direction:column;gap:16px;padding-bottom:16px}
.chcol ol,.chcol ul{margin:8px 0;padding-left:1.4em}
.ch-side{overflow:auto;min-height:0}
.cite-row{display:flex;gap:8px;align-items:baseline;padding:8px 0;color:var(--text-body);text-decoration:none;box-shadow:0 -1px 0 rgba(255,255,255,.07)}
@media (max-width:1100px){.pg-chat{grid-template-columns:220px minmax(0,1fr)} .ch-side{display:none}}
@media (max-width:760px){.pg-chat{grid-template-columns:1fr} .ch-list{display:none} .ch-main{height:85vh}}
/* editor */
.pg-editor{grid-template-columns:220px minmax(0,1fr) 300px;grid-template-rows:auto 1fr;height:100vh}
.ed-tools{grid-column:1 / -1;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.ed-outline{display:flex;flex-direction:column;gap:2px;min-height:0}
.ed-doc{padding:0;display:flex;flex-direction:column;min-height:0}
.ed-doc .region-scroll{flex:1;min-height:0;padding:var(--space-window) 32px}
.doc{max-width:680px;margin:0 auto} .doc h2{font-size:26px;margin:8px 0 4px;color:var(--text-primary)} .doc h3{font-size:18px;margin:32px 0 8px;color:var(--text-primary)} .doc p{margin:0 0 16px}
.ed-comments{overflow:auto;min-height:0}
.cm{padding:12px 0;display:flex;flex-direction:column;gap:6px} .cm+.cm{box-shadow:0 -1px 0 rgba(255,255,255,.07)} .cm p{margin:0}
@media (max-width:1100px){.pg-editor{grid-template-columns:minmax(0,1fr) 280px} .ed-outline{display:none}}
@media (max-width:760px){.pg-editor{grid-template-columns:1fr;height:auto} .ed-comments{max-height:none}}
/* phone */
.pg-phone{justify-items:center;grid-template-columns:minmax(0,1fr)}
.phone{width:390px;max-width:100%;height:800px;max-height:calc(100vh - 32px);box-sizing:border-box;padding:12px;background:#121214;box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);display:flex;flex-direction:column}
.phone .header{display:flex;align-items:center;gap:8px}
.ph-list{flex:1;min-height:0;padding:0;display:flex;flex-direction:column}
.ph-list .region-scroll{flex:1;min-height:0}
'''

html=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>UIテンプレート 現状デモ（ダッシュボード）</title>
<style>
{css}
/* ============ DEMO ONLY below this line (not part of the template) ============ */

/* ---- page layout ---- */
.ic{{flex:none;display:block}}
.app{{display:grid;grid-template-columns:clamp(200px,15vw,232px) minmax(0,1fr) clamp(300px,24vw,400px);grid-template-rows:auto 1fr;gap:16px;padding:16px;box-sizing:border-box;align-items:start}}
.side{{grid-row:1 / 3;position:sticky;top:16px;height:calc(100vh - 32px);display:flex;flex-direction:column;gap:4px;padding:16px 8px}}
.header{{grid-column:2;display:flex;align-items:center;flex-wrap:wrap;gap:8px;min-width:0}}
.header h1{{margin:0 8px 0 0;font-size:22px;color:var(--text-primary);font-weight:700}}
.header .btn{{flex:none}}
.main{{display:flex;flex-direction:column;gap:16px;min-width:0;container:main/inline-size}}
.row2{{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:16px;align-items:stretch}}
@container main (max-width:720px){{.row2{{grid-template-columns:1fr}}}}
.chat-win{{grid-column:3;grid-row:1 / 3;position:sticky;top:16px;height:calc(100vh - 32px)}}
@media (max-width:1180px){{.app{{grid-template-columns:72px minmax(0,1fr) 320px}} .side .nav span,.side .nav b,.me-card .lines{{display:none}} .brand{{font-size:0}} .side .nav{{justify-content:center;padding:0}} .brand{{justify-content:center;padding:4px 0 16px}} .me-card{{justify-content:center;padding:8px 0}}}}
@media (max-width:960px){{.app{{grid-template-columns:72px minmax(0,1fr)}} .chat-win{{grid-column:2;grid-row:auto;position:relative;top:0;height:640px}}}}
.grow{{flex:1}}
.region p{{margin:0}}
.lines{{display:flex;flex-direction:column;min-width:0}}
.head{{display:flex;align-items:center;flex-wrap:wrap;gap:8px;min-height:var(--button-height);margin-bottom:16px}}
.bar{{display:flex;align-items:center;flex-wrap:wrap;gap:8px}}

/* ---- windows with a header row, a scrolling body and a footer row ---- */
.tbl-win,.chat-win{{padding:0;display:flex;flex-direction:column;min-height:0}}
.tbl-win{{height:560px;container:tbl/inline-size}}
.bar-top{{order:-1;padding:var(--space-window) var(--space-window) 8px}}
.bar-bottom{{order:2;padding:8px var(--space-window) var(--space-window)}}
.tbl-win .region-scroll,.chat-win .region-scroll{{flex:1;min-height:0}}
.chat-win .region-scroll{{padding:0 var(--space-window);display:flex;flex-direction:column;gap:16px}}

/* ---- sidebar ---- */
.brand{{display:flex;align-items:center;gap:8px;padding:4px 8px 16px;font-weight:700;color:var(--text-primary)}}
.brand .logo{{width:26px;height:26px;background:oklch(.65 .15 262)}}
.nav{{display:flex;align-items:center;gap:12px;height:38px;padding:0 12px;color:var(--text-body);text-decoration:none}}
.nav:hover{{background:rgba(255,255,255,.05)}}
.nav.is-cur{{background:rgba(255,255,255,.1);color:var(--text-primary)}}
.nav b{{margin-left:auto;font-weight:400;font-size:12px;color:var(--text-sub)}}
.side .sep{{height:1px;background:rgba(255,255,255,.08);margin:12px 8px}}
.side .grow{{flex:1}}
.me-card{{display:flex;align-items:center;gap:12px;padding:8px}}
.av{{width:32px;height:32px;display:grid;place-items:center;flex:none;font-size:13px;color:var(--text-primary);background:rgba(255,255,255,.1)}}

/* ---- content (provisional, not decided) ---- */
.kpis{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px 32px}}
@container main (max-width:820px){{.kpis{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
.kv{{display:flex;align-items:baseline;gap:4px;margin-top:4px;flex-wrap:wrap}}
.big{{font-size:32px;font-weight:700;color:var(--text-primary);line-height:1.15;font-variant-numeric:tabular-nums}}
.unit{{color:var(--text-sub)}}
.kfoot{{display:flex;align-items:baseline;gap:4px 8px;margin-top:4px;font-size:13px;flex-wrap:wrap}}
.delta.good{{color:oklch(.82 .12 150)}} .delta.bad{{color:oklch(.78 .13 20)}}
.spark{{margin-left:auto;width:72px;max-width:40%;height:28px;align-self:flex-end}}
.spark polyline{{fill:none;stroke:rgba(255,255,255,.55);stroke-width:1.5;vector-effect:non-scaling-stroke}}
.legend-s{{display:flex;gap:16px;font-size:13px;color:var(--text-sub)}} .legend-s i{{display:inline-block;width:14px;height:2px;vertical-align:middle;margin-right:6px}}
.chartwin{{display:flex;flex-direction:column}}
.chartbox{{flex:1;min-height:200px;position:relative}}
.chart{{position:absolute;inset:0;width:100%;height:100%;display:block;overflow:visible}}
.chart .grid line{{stroke:rgba(255,255,255,.08);stroke-width:1}}
.chart text{{fill:var(--text-sub);font-size:11px}}
.chart .l1{{fill:none;stroke:var(--r-glow);stroke-width:2}}
.chart .l2{{fill:none;stroke:rgba(255,255,255,.5);stroke-width:1.5;stroke-dasharray:4 4}}
.chart .dot{{fill:var(--r-glow)}}
.alert{{display:flex;gap:12px;padding:12px 0}} .alert+.alert{{box-shadow:0 -1px 0 rgba(255,255,255,.07)}}
.alert .n{{font-size:22px;font-weight:700;color:var(--text-primary);width:32px;font-variant-numeric:tabular-nums;line-height:1.2}}
.cols,.tr{{display:grid;grid-template-columns:18px 52px minmax(0,1fr) 64px 32px 48px 84px 64px;gap:16px;align-items:center}}
.cols{{padding:0 16px;font-size:12px;color:var(--text-sub);margin-top:16px}}
.tr{{margin:0 var(--space-window);padding:8px 16px;min-height:48px;box-sizing:border-box;cursor:pointer}}
.tr+.tr{{box-shadow:0 -1px 0 rgba(255,255,255,.07)}}
.tr:hover{{background:rgba(255,255,255,.05)}} .tr.is-sel{{background:rgba(255,255,255,.07)}}
@container tbl (max-width:680px){{.cols,.tr{{grid-template-columns:18px minmax(0,1fr) 64px 84px}} .c-id,.c-pri,.c-who,.c-time{{display:none}}}}
@container tbl (max-width:460px){{.cols,.tr{{grid-template-columns:18px minmax(0,1fr) 84px}} .c-type{{display:none}}}}
.subj{{color:var(--text-primary);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.num{{text-align:right}} .mono{{font-variant-numeric:tabular-nums}}
.pri{{font-size:13px;color:var(--text-sub)}} .pri.p高{{color:var(--text-primary);font-weight:700}}
.st{{display:inline-flex;align-items:center;gap:8px;white-space:nowrap}} .st i{{width:7px;height:7px;border-radius:50%;background:oklch(.75 .14 var(--th))}}
.selinfo{{color:var(--text-primary)}}
.team{{display:flex;align-items:center;gap:12px;padding:8px 0}} .team+.team{{box-shadow:0 -1px 0 rgba(255,255,255,.07)}}
.msg{{display:flex;flex-direction:column;gap:4px}}
.me{{align-self:flex-end;max-width:82%;padding:8px 16px;background:rgba(255,255,255,.09);color:var(--text-primary)}}
.cite{{display:flex;flex-direction:column;margin-top:8px}}
.cite a{{display:flex;gap:8px;align-items:baseline;padding:8px 0;color:var(--text-body);text-decoration:none;box-shadow:0 -1px 0 rgba(255,255,255,.07)}}
.tmp-tag{{display:inline-block;font-size:12px;line-height:20px;padding:0 8px;white-space:nowrap;color:oklch(.9 .07 var(--th));background:color-mix(in oklch, oklch(.62 .14 var(--th)) 26%, transparent)}}
.tmp-field{{flex:1;min-width:0;height:var(--button-height);display:flex;align-items:center;gap:8px;padding:0 16px;box-sizing:border-box;cursor:text;color:var(--text-sub);background:rgba(255,255,255,.08)}}
.tmp-field input{{all:unset;flex:1;min-width:0;font:inherit;color:var(--text-primary)}}
.tmp-field input::placeholder{{color:rgba(255,255,255,.42)}}
.tmp-check{{position:relative;width:18px;height:18px;flex:none;cursor:pointer}}
.tmp-check input{{position:absolute;inset:0;opacity:0;margin:0;cursor:pointer}}
.tmp-check span{{position:absolute;inset:0;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3)}}
.tmp-check input:checked+span{{background:oklch(.58 var(--button-chroma) var(--h));box-shadow:none}}
.tmp-check input:checked+span::after{{content:"";position:absolute;left:6px;top:2.5px;width:4px;height:8px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg)}}
.tmp-toggle{{position:relative;width:40px;height:24px;flex:none}}
.tmp-toggle input{{position:absolute;opacity:0;inset:0;margin:0;cursor:pointer}}
.tmp-toggle span{{position:absolute;inset:0;background:rgba(255,255,255,.14)}}
.tmp-toggle span::after{{content:"";position:absolute;top:3px;left:3px;width:18px;height:18px;background:#fff;transition:.2s}}
.tmp-toggle input:checked+span{{background:oklch(.58 var(--button-chroma) var(--h))}} .tmp-toggle input:checked+span::after{{transform:translateX(16px)}}
*{{scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.18) transparent}}

{PAGECSS}
/* ---- review: darker window surface (template keeps its values; this only previews) ---- */
.dk1 .region{{--fill:linear-gradient(135deg in oklab, oklch(calc(var(--fill-l1) - .05) calc(var(--button-chroma) * var(--fill-c)) var(--h)), oklch(calc(var(--fill-l2) - .05) calc(var(--button-chroma) * var(--fill-c)) calc(var(--h) + var(--fill-shift))))}}
.dk2 .region{{--fill:linear-gradient(135deg in oklab, oklch(calc(var(--fill-l1) - .09) calc(var(--button-chroma) * var(--fill-c)) var(--h)), oklch(calc(var(--fill-l2) - .09) calc(var(--button-chroma) * var(--fill-c)) calc(var(--h) + var(--fill-shift))))}}
.dk3 .region{{--fill:linear-gradient(135deg in oklab, oklch(calc(var(--fill-l1) - .09) calc(var(--button-chroma) * var(--fill-c) * .7) var(--h)), oklch(calc(var(--fill-l2) - .09) calc(var(--button-chroma) * var(--fill-c) * .7) calc(var(--h) + var(--fill-shift))))}}

/* ---- review panel (not part of the UI) ---- */
.allroles{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:16px}}
.allroles .region{{display:flex;flex-direction:column;gap:8px;align-items:flex-start;min-height:150px}}
.review{{position:fixed;left:24px;bottom:84px;width:210px;max-height:calc(100vh - 120px);overflow:auto;z-index:50;padding:10px;background:#000d;font-size:12px;color:#aaa}}
.review summary{{cursor:pointer}} .review[open] summary{{margin-bottom:6px}}
.review .opts{{display:flex;flex-wrap:wrap;gap:6px}} .review .lab{{width:100%;margin-top:6px}}
.review button{{font:inherit;font-size:12px;padding:4px 10px;border:1px solid #444;background:#222;color:#ccc;cursor:pointer}}
.review button.on{{background:#e5e5ea;color:#161618}}
@media (max-width:1180px){{.review{{left:auto;right:16px;bottom:16px}}}}
.show-tmp .tmp{{outline:1px dashed #ffd60a;outline-offset:1px}}
</style></head><body>
<div class="app" id="app">

 <aside class="region role-gray side">
  <div class="brand"><span class="logo"></span>Helpline</div>
  {navh}
  <div class="sep"></div>
  <a class="nav tmp" href="#">{ic("gear")}<span>設定</span></a>
  <div class="grow"></div>
  <div class="me-card"><span class="av">村</span><div class="lines"><span>村上 彩</span><span class="text-sub">サポートリーダー</span></div></div>
 </aside>

 <header class="header">
  <h1>ダッシュボード</h1>
  <button class="btn">{ic("cal",16)}11月5日〜11月18日{ic("down",16)}</button>
  <button class="btn">すべてのチーム{ic("down",16)}</button>
  <span class="grow"></span>
  <label class="tmp-field tmp" style="flex:0 1 280px;min-width:120px">{ic("search",16)}<input placeholder="チケット・顧客を検索"></label>
  <button class="btn-icon" aria-label="通知">{ic("bell")}</button>
 </header>

 <main class="main">
  <section class="region role-gray">
   <div class="head"><span class="region-title">概要</span><span class="grow"></span><span class="text-sub">11月18日 15:42 更新</span></div>
   <div class="kpis">{kp}</div>
  </section>

  <div class="row2">
   <section class="region role-orange chartwin">
    <div class="head"><span class="region-title">チケット数の推移</span><div class="legend-s tmp" style="margin-left:8px;white-space:nowrap"><span><i style="background:var(--r-glow)"></i>受付</span><span><i style="background:rgba(255,255,255,.5)"></i>解決</span></div><span class="grow"></span>
     <button class="tab is-on">日</button><button class="tab tmp">週</button><button class="tab tmp">月</button></div>
    <div class="chartbox tmp"><svg class="chart" id="chart"></svg></div>
   </section>
   <section class="region role-red">
    <div class="head"><span class="region-title">要対応</span></div>
    <div class="alert"><span class="n">3</span><div class="lines"><span>返信期限を過ぎたチケット</span><span class="text-sub">最も古いもの：#4816</span></div></div>
    <div class="alert"><span class="n">2</span><div class="lines"><span>担当者がいないチケット</span><span class="text-sub">どちらも優先度「高」</span></div></div>
    <div class="alert"><span class="n">1</span><div class="lines"><span>満足度「1」の評価</span><span class="text-sub">#4790 請求金額が二重</span></div></div>
    <div class="bar" style="display:flex;flex-wrap:wrap;gap:8px;margin-top:16px"><button class="btn">あとで</button><span style="flex:1"></span><button class="btn-fill">期限切れを確認</button></div>
   </section>
  </div>

  <section class="region role-blue tbl-win">
   <div class="region-scroll">{rows}</div>
   <div class="bar-top">
    <div class="bar"><span class="region-title">チケット</span><span class="text-sub" style="margin-left:4px">128件</span><span class="grow"></span>
     <button class="chip is-on">すべて</button><button class="chip tmp">未対応</button><button class="chip tmp">自分の担当</button><button class="chip tmp">優先度：高</button>
     <button class="btn-icon" aria-label="絞り込み">{ic("filter")}</button><button class="btn-icon" aria-label="並べ替え">{ic("sort")}</button></div>
    <div class="cols tmp"><span></span><span class="c-id">番号</span><span>件名</span><span class="c-type">種類</span><span class="c-pri">優先</span><span class="c-who">担当</span><span>状態</span><span class="num c-time">更新</span></div>
   </div>
   <div class="bar-bottom"><div class="bar"><span class="selinfo">3件を選択中</span><button class="btn">選択を解除</button><span class="grow"></span><button class="btn">担当者を変更</button><button class="btn">優先度を変更</button><button class="btn-fill">解決にする</button></div></div>
  </section>

  <section class="region role-green">
   <div class="head"><span class="region-title">担当者</span><span class="grow"></span><span class="text-sub">受付中</span></div>
   <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));column-gap:32px">
   {"".join(f'<div class="team tmp"><span class="av">{n[0]}</span><div class="lines" style="flex:1"><span>{n}</span><span class="text-sub">{s}</span></div><label class="tmp-toggle tmp"><input type="checkbox" {"checked" if on else ""}><span></span></label></div>' for n,s,on in team)}
   </div>
  </section>
  <div class="allroles"><div class="text-sub" style="grid-column:1/-1">確認用：役割の色10種（画面の一部ではありません）</div><section class="region role-gray"><div class="region-title">グレー</div><p class="text-sub">role-gray</p><button class="btn-fill">ボタン</button></section><section class="region role-red"><div class="region-title">赤</div><p class="text-sub">role-red</p><button class="btn-fill">ボタン</button></section><section class="region role-orange"><div class="region-title">オレンジ</div><p class="text-sub">role-orange</p><button class="btn-fill">ボタン</button></section><section class="region role-yellow"><div class="region-title">黄</div><p class="text-sub">role-yellow</p><button class="btn-fill">ボタン</button></section><section class="region role-lime"><div class="region-title">黄緑</div><p class="text-sub">role-lime</p><button class="btn-fill">ボタン</button></section><section class="region role-green"><div class="region-title">緑</div><p class="text-sub">role-green</p><button class="btn-fill">ボタン</button></section><section class="region role-sky"><div class="region-title">水色</div><p class="text-sub">role-sky</p><button class="btn-fill">ボタン</button></section><section class="region role-blue"><div class="region-title">青</div><p class="text-sub">role-blue</p><button class="btn-fill">ボタン</button></section><section class="region role-purple"><div class="region-title">紫</div><p class="text-sub">role-purple</p><button class="btn-fill">ボタン</button></section><section class="region role-pink"><div class="region-title">ピンク</div><p class="text-sub">role-pink</p><button class="btn-fill">ボタン</button></section></div>
 </main>

 <section class="region role-purple chat-win">
  <div class="region-scroll">
   <div class="msg"><span class="text-sub">AI　15:31</span><p>おはようございます。今朝は「ログイン後に画面が真っ白になる」の問い合わせが、昨日の同じ時間の3倍来ています。11月17日 22時のリリース以降に集中しています。</p></div>
   <div class="me">関係するチケットを出して</div>
   <div class="msg"><span class="text-sub">AI　15:32</span><p>該当しそうなものは5件です。どれもSafariからのアクセスで、同じエラーコードが出ています。</p>
    <div class="cite"><a href="#"><span class="text-sub mono">#4821</span>ログイン後に画面が真っ白になる</a><a href="#"><span class="text-sub mono">#4815</span>検索結果が古いまま更新されない</a><a href="#"><span class="text-sub mono">#4806</span>権限設定が反映されない</a></div></div>
   <div class="me">開発チームに共有する文面を作って</div>
   <div class="msg"><span class="text-sub">AI　15:33</span><p>まとめました。件数、発生し始めた時刻、共通するブラウザとエラーコード、再現手順を入れています。送る前に再現手順だけ確認してください。</p></div>
   <div class="me">ありがとう。お客さま向けの一次返信も</div>
   <div class="msg"><span class="text-sub">AI　15:34</span><p>5件それぞれに合わせた返信の下書きを作りました。共通部分は「現在調査中であること」と「回避策としてChromeでのログイン」です。</p></div>
  </div>
  <div class="bar-top"><div class="bar"><span class="region-title">AIアシスタント</span><span class="grow"></span><button class="btn-icon" aria-label="新しい会話">{ic("plus")}</button><button class="btn-icon" aria-label="その他">{ic("more")}</button></div></div>
  <div class="bar-bottom"><div class="bar"><label class="tmp-field tmp"><input placeholder="質問を入力"></label><button class="btn-fill" aria-label="送信">{ic("send")}</button></div></div>
 </section>
</div>

{PAGES}

<details class="review" open><summary>確認用（画面の一部ではありません）</summary><div class="opts">
<span class="lab">面の暗さ</span><button data-d="" class="on">今</button><button data-d="dk1">暗め</button><button data-d="dk2">かなり暗め</button><button data-d="dk3">かなり暗め・色も控えめ</button>
<span class="lab">サンプル画面</span><button data-p="dash" class="on">ダッシュボード</button><button data-p="inbox">受信箱（3列）</button><button data-p="settings">設定（1枚の長いウィンドウ）</button><button data-p="kanban">カンバン（横スクロール）</button><button data-p="chat">チャット</button><button data-p="editor">文書エディタ</button><button data-p="phone">スマホ幅</button>
<span class="lab"></span><button id="tg">仮の部分に点線</button></div></details>
<script>
document.querySelectorAll(".review button[data-g]").forEach(b=>b.onclick=()=>{{const g=b.dataset.g,a=document.getElementById("app");document.querySelectorAll(`.review button[data-g="${{g}}"]`).forEach(x=>{{x.classList.remove("on");a.classList.remove(x.dataset.v)}});b.classList.add("on");a.classList.add(b.dataset.v);}});
if(innerWidth<1180)document.querySelector(".review").open=false;
document.getElementById("tg").onclick=e=>{{e.target.classList.toggle("on",document.body.classList.toggle("show-tmp"))}};
document.body.dataset.page="dash";
document.querySelectorAll(".review button[data-d]").forEach(b=>b.onclick=()=>{{document.querySelectorAll(".review button[data-d]").forEach(x=>{{x.classList.remove("on");if(x.dataset.d)document.body.classList.remove(x.dataset.d)}});b.classList.add("on");if(b.dataset.d)document.body.classList.add(b.dataset.d);}});
document.querySelectorAll(".review button[data-p]").forEach(b=>b.onclick=()=>{{document.querySelectorAll(".review button[data-p]").forEach(x=>x.classList.remove("on"));b.classList.add("on");document.body.dataset.page=b.dataset.p;scrollTo(0,0);}});
document.querySelectorAll(".tr input").forEach(c=>c.onchange=()=>{{c.closest(".tr").classList.toggle("is-sel",c.checked);document.querySelector(".selinfo").textContent=document.querySelectorAll(".tr input:checked").length+"件を選択中"}});
</script>


<script>
// provisional chart: drawn at the real size of its box (no stretched text)
(()=>{{const recv=[62,58,71,66,80,54,49,75,83,77,91,88,70,96], solv=[55,60,63,64,70,58,51,66,72,79,80,84,76,82], days=[5,6,7,8,9,10,11,12,13,14,15,16,17,18], svg=document.getElementById("chart"), box=svg.parentElement, mx=110, NS="http://www.w3.org/2000/svg";
function draw(){{const W=box.clientWidth,H=box.clientHeight,L=28,R=8,T=8,B=22,x=i=>L+i*(W-L-R)/(recv.length-1),y=v=>T+(H-T-B)*(1-v/mx);
 const line=v=>v.map((n,i)=>(i?"L":"M")+x(i).toFixed(1)+","+y(n).toFixed(1)).join(" ");
 let g="";for(const t of [0,25,50,75,100])g+=`<line x1="${{L}}" x2="${{W-R}}" y1="${{y(t)}}" y2="${{y(t)}}"/><text x="${{L-8}}" y="${{y(t)+4}}" text-anchor="end">${{t}}</text>`;
 let xl="";days.forEach((d,i)=>{{if(d%2)xl+=`<text x="${{x(i)}}" y="${{H-4}}" text-anchor="middle">11/${{d}}</text>`}});
 svg.setAttribute("viewBox",`0 0 ${{W}} ${{H}}`);
 svg.innerHTML=`<g class="grid">${{g}}</g><g>${{xl}}</g><path d="${{line(solv)}}" class="l2"/><path d="${{line(recv)}}" class="l1"/><circle cx="${{x(recv.length-1)}}" cy="${{y(recv[recv.length-1])}}" r="4" class="dot"/>`;}}
new ResizeObserver(draw).observe(box);draw();}})();
</script>
</body></html>'''
open(os.path.join(HERE,"index.html"),"w").write(html)
