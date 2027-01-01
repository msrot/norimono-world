# のりものコレクション 配布データの出典

道路・鉄道・水面・土地利用・施設・信号・建物等は [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータを抽出し、ゲーム用に簡略化・統合しています。加工した地理データベースは [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供します。初回データの配布用コピーは[データのリリース](https://github.com/msrot/norimono-world/releases) の geodata.zip、追加地域のデータと出典は[国立から沼津方面へ広がる地域データ](regions/v1/)に収録しています。ゲームのコードや独自モデルにはこのライセンスは適用されません。

## 地図・地形・建物

- [国土地理院の地理院タイル](https://maps.gsi.go.jp/development/ichiran.html#seamlessphoto) の全国最新写真（シームレス）と[標高タイル](https://maps.gsi.go.jp/development/demtile.html) を切り出し、再投影・合成・標本化しました。遠景には SRTM data courtesy of the U.S. Geological Survey を加工して使用しています。
- [東京都の多摩地域の点群・オルソ画像（2023年度）](https://www.geospatial.jp/ckan/dataset/tokyopc-tama-2023)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）を建物の形状の照合に利用しました。
- **街路樹**　東京都建設局「都道の街路樹」[多摩地域](https://spec.api.metro.tokyo.lg.jp/spec/t000014d2000000029-6cc166850be3001e81d59b14115c11a4-0)・[23区](https://www.opendata.metro.tokyo.lg.jp/kensetsu/tokyo_gairoju.csv)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）、東京都都市整備局「[緑のオープンデータ](https://www.metro.tokyo.lg.jp/information/press/2026/02/2026020204)」の[街路樹](https://data.storage.data.metro.tokyo.lg.jp/toshiseibi/02_gairoju.zip)（CC BY）、[© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) の樹木の位置を加工しました。木ごとの記録を優先し、路線単位の資料では樹種や本数から植える場所を推定しています。国立駅北口の北第1号線はハナミズキ26本の路線データを使っています。木の大きさや種類、花や紅葉の時期はゲーム用に簡略化しました。
- 学校の位置は国土交通省 [国土数値情報（学校データ）2023年度版](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-P29-2023.html)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）を加工しました。文部科学省 [学校コード一覧 令和8年5月1日時点（暫定版）](https://www.mext.go.jp/b_menu/toukei/mext_01087.html)（[利用規約](https://www.mext.go.jp/b_menu/1351168.htm)）と照合し、名称変更や廃校情報を反映して表示名を短縮しています。学校の位置や在校状況は現地と異なる場合があります。学校名簿由来の1,506件を独立した Schools.bytes に収録しました。
- 駅名・駅位置・路線名は、国土交通省 [国土数値情報（鉄道データ）2025年度版](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N02-2025.html) を加工して作成しました。[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) で提供された駅の線形から長さの中点を求め、同名の同一駅グループをまとめて、ゲームの座標に変換しています。路線の線形から表示位置を作り、一部の路線名には事業者の略称を付けました。駅と路線のデータは道路データと別々に収録しています。
- 建物の形状と高さ　[国土交通省 プロジェクト PLATEAU](https://www.mlit.go.jp/plateau/site-policy/) の3D都市モデルを加工して作成しました。対象範囲を切り出し、重複を減らし、位置・輪郭・高さ・用途を簡略化しています。未収録の高さや外観はゲーム内で補っています。整備年ごとに収録範囲や精度が異なります。

[3D都市モデル立川市（2025年度）](https://www.geospatial.jp/ckan/dataset/plateau-13202-tachikawa-shi-2025)、[PLATEAU 国立市 2025年度](https://www.geospatial.jp/ckan/dataset/plateau-13215-kunitachi-shi-2025)、[国立市](https://www.geospatial.jp/ckan/dataset/plateau-13215-kunitachi-shi-2025)、[国分寺市](https://www.geospatial.jp/ckan/dataset/plateau-13214-kokubunji-shi-2025)、[立川市](https://www.geospatial.jp/ckan/dataset/plateau-13202-tachikawa-shi-2025)、[府中市](https://www.geospatial.jp/ckan/dataset/plateau-13206-fuchu-shi-2025)、[小金井市](https://www.geospatial.jp/ckan/dataset/plateau-13210-koganei-shi-2025)、[小平市](https://www.geospatial.jp/ckan/dataset/plateau-13211-kodaira-shi-2025)、[日野市](https://www.geospatial.jp/ckan/dataset/plateau-13212-hino-shi-2025)、[調布市](https://www.geospatial.jp/ckan/dataset/plateau-13208-chofu-shi-2025)、[昭島市](https://www.geospatial.jp/ckan/dataset/plateau-13207-akishima-shi-2025)、[東大和市](https://www.geospatial.jp/ckan/dataset/plateau-13220-higashiyamato-shi-2025)、[武蔵村山市](https://www.geospatial.jp/ckan/dataset/plateau-13223-musashimurayama-shi-2025)、[東村山市](https://www.geospatial.jp/ckan/dataset/plateau-13213-higashimurayama-shi-2025)、[福生市](https://www.geospatial.jp/ckan/dataset/plateau-13218-fussa-shi-2025)、[三鷹市](https://www.geospatial.jp/ckan/dataset/plateau-13204-mitaka-shi-2025)、[武蔵野市](https://www.geospatial.jp/ckan/dataset/plateau-13203-musashino-shi-2025)、[稲城市](https://www.geospatial.jp/ckan/dataset/plateau-13225-inagi-shi-2025)、[多摩市](https://www.geospatial.jp/ckan/dataset/plateau-13224-tama-shi-2025)、[瑞穂町](https://www.geospatial.jp/ckan/dataset/plateau-13303-mizuho-machi-2025)、[所沢市](https://www.geospatial.jp/ckan/dataset/plateau-11208-tokorozawa-shi-2024)、[千代田区](https://www.geospatial.jp/ckan/dataset/plateau-13101-chiyoda-ku-2025)、[中央区](https://www.geospatial.jp/ckan/dataset/plateau-13102-chuo-ku-2025)、[港区](https://www.geospatial.jp/ckan/dataset/plateau-13103-minato-ku-2025)、[新宿区](https://www.geospatial.jp/ckan/dataset/plateau-13104-shinjuku-ku-2025)、[文京区](https://www.geospatial.jp/ckan/dataset/plateau-13105-bunkyo-ku-2025)、[台東区](https://www.geospatial.jp/ckan/dataset/plateau-13106-taito-ku-2025)、[墨田区](https://www.geospatial.jp/ckan/dataset/plateau-13107-sumida-ku-2025)、[江東区](https://www.geospatial.jp/ckan/dataset/plateau-13108-koto-ku-2025)、[品川区](https://www.geospatial.jp/ckan/dataset/plateau-13109-shinagawa-ku-2025)、[目黒区](https://www.geospatial.jp/ckan/dataset/plateau-13110-meguro-ku-2025)、[大田区](https://www.geospatial.jp/ckan/dataset/plateau-13111-ota-ku-2025)、[世田谷区](https://www.geospatial.jp/ckan/dataset/plateau-13112-setagaya-ku-2025)、[渋谷区](https://www.geospatial.jp/ckan/dataset/plateau-13113-shibuya-ku-2025)、[中野区](https://www.geospatial.jp/ckan/dataset/plateau-13114-nakano-ku-2025)、[杉並区](https://www.geospatial.jp/ckan/dataset/plateau-13115-suginami-ku-2025)、[豊島区](https://www.geospatial.jp/ckan/dataset/plateau-13116-toshima-ku-2025)、[北区](https://www.geospatial.jp/ckan/dataset/plateau-13117-kita-ku-2025)、[荒川区](https://www.geospatial.jp/ckan/dataset/plateau-13118-arakawa-ku-2025)、[板橋区](https://www.geospatial.jp/ckan/dataset/plateau-13119-itabashi-ku-2025)、[練馬区](https://www.geospatial.jp/ckan/dataset/plateau-13120-nerima-ku-2025)、[足立区](https://www.geospatial.jp/ckan/dataset/plateau-13121-adachi-ku-2025)、[葛飾区](https://www.geospatial.jp/ckan/dataset/plateau-13122-katsushika-ku-2025)、[江戸川区](https://www.geospatial.jp/ckan/dataset/plateau-13123-edogawa-ku-2025)、[横浜市 2024年度](https://www.geospatial.jp/ckan/dataset/plateau-14100-yokohama-shi-2024)、[川崎市 2022年度](https://www.geospatial.jp/ckan/dataset/plateau-14130-kawasaki-shi-2022)

## あわしまマリンパーク

[国土交通省 PLATEAU 沼津市 2021](https://www.geospatial.jp/ckan/dataset/plateau-22203-numazu-shi-2021)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）の建物形状と、[地理院タイル](https://maps.gsi.go.jp/development/ichiran.html)の標高を加工しました。空中写真は位置関係の参照に使用しました。海岸線、道路、参道は [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータに基づきます。[加工した地理データ](docs/awashima/survey.json.gz) を [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供しています。[制作資料と加工内容](docs/awashima/CREDITS.md)もご覧ください。

## 富士スバルライン五合目

[国土地理院の地理院タイル](https://maps.gsi.go.jp/development/ichiran.html)の標高、地図、空中写真を加工し、広場や駐車場、登山道と建物を地形に合わせました。建物の輪郭、地名、登山道の一部には [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータを使用しました。[参照範囲の地理データ](https://msrot.github.io/norimono-world/fuji-fifth/survey.osm.gz) は [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供します。[参考にした地図・写真・映像](https://github.com/msrot/norimono-world/blob/main/docs/fuji-fifth/CREDITS.md)

## 富士山頂

[国土地理院の地理院タイル](https://maps.gsi.go.jp/development/ichiran.html)の標高、地図、空中写真を加工し、火口壁と山腹に起伏を付けました。建物の輪郭、地名、登山道の一部は [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータを使用しました。[参照範囲の地理データ](https://msrot.github.io/norimono-world/fuji-summit/survey.osm.gz) は [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供します。[参考にした地図・写真・映像](https://github.com/msrot/norimono-world/blob/main/docs/fuji-summit/CREDITS.md)

## 沼津御用邸記念公園

国土交通省の [3D都市モデル 沼津市（2021年度）](https://www.geospatial.jp/ckan/dataset/plateau-22203-numazu-shi-2021) を加工し、建物の外形と高さを参照しました。[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) が適用されます。沼津市の配置図と平面図、樹木分布図、国土地理院の[空中写真](https://maps.gsi.go.jp/#18/35.07104/138.87333/) で園内と海岸を照合しました。

[© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) の道路、公園などを加工しました。[地理データ](docs/numazu-goyotei/survey.json.gz) は [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供します。[参考資料と再現の範囲](docs/numazu-goyotei/CREDITS.md)

## 沼津駅と駅前

施設 `station.numazu` v1.0.0 は高架化前の沼津駅が題材です。軌道と道路、建物の外形には [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)（[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)）の[沼津駅付近のデータ](https://www.openstreetmap.org/#map=18/35.10313/138.8593)を加工して使用しました。[国土地理院の全国最新写真（シームレス）](https://maps.gsi.go.jp/development/ichiran.html)と周辺地形を参照しました。

- 構内と駅ビルの接続は [JR東海 沼津駅構内図](https://railway.jr-central.co.jp/station-guide/shizuoka/numazu/map.html)と[沼津駅ビル アントレ](https://www.parche.co.jp/antre/)、駅前広場は[沼津市のバス路線図](https://www.city.numazu.shizuoka.jp/kurashi/access/bus/shinai/rosenzu.htm)を参照しました。
- 立体形状や色は [構内の映像](https://www.youtube.com/watch?v=V-7POPsgzjo)、[北口の映像](https://www.youtube.com/watch?v=vm2ceu-1pXg)、[南口の映像](https://www.youtube.com/watch?v=Jz2nSa58N2E)、富士山周辺の案内にある[南口](https://fuji3po.com/numazu/use/numazu_mi.html)と[北口](https://fuji3po.com/numazu/use/numazu_k.html)、[駅ラブの構内写真](https://ekilove.net/沼津駅_jr東海道線)を参考にしました。

写真・映像・構内図の原本は収録していません。駅と周囲の建物、案内表示や商品はゲーム用に作成しました。店舗内の配置、建物の高さ、案内の時刻などは推定や演出を含みます。実際の移動や乗り換えには鉄道会社などの案内をご利用ください。

## 狩野川・御成橋

[国土交通省の3D都市モデル 沼津市 2021年度](https://www.geospatial.jp/ckan/dataset/plateau-22203-numazu-shi-2021)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）と [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータを加工し、国土地理院の空中写真を参照しました。OpenStreetMapに由来する[加工済みの地理データ](docs/kanogawa/survey.json.gz)は [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供します。[出典と加工内容](docs/kanogawa/CREDITS.md)もご参照ください。

## 沼津港とその周辺

国土交通省の[3D都市モデル（Project PLATEAU）沼津市（2021年度）](https://www.geospatial.jp/ckan/dataset/plateau-22203-numazu-shi-2021)を加工し、建物の外形、高さ、屋根をゲームの座標系に変換しました。[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) が適用されます。国土地理院の[地理院地図・空中写真](https://maps.gsi.go.jp/#18/35.083/138.856/)で岸壁、屋根、植栽、船などの配置を確認しました。

海岸線、道路、水域、公園などは [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータを加工しました。[加工した地理データ](docs/numazu-port/survey.json.gz)の features を [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供します。内装・植栽・係留状況には推定と演出を含みます。[施設ごとの資料と加工箇所](docs/numazu-port/CREDITS.md)をご覧ください。

## 谷保駅と駅前

[JR東日本の谷保駅構内図](https://www.jreast.co.jp/estation/stations/1599.html)と[国立市のバス停案内](https://www.city.kunitachi.tokyo.jp/soshiki/Dept06/Div02/Sec06/gyomu/0505/0508/8610.html)、駅を歩く動画や写真を参考に、駅舎と周辺の設備をゲーム用に制作しました。駅前の広場や道路は国土地理院の[地理院タイル](https://maps.gsi.go.jp/development/ichiran.html)（全国最新写真・標準地図）と [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータを加工し、既存の街の地形に合わせています。

案内図はゲーム内の歩行面と階段の位置から生成しました。現地の写真・動画や鉄道事業者の構内図は配信ファイルに含めていません。ゲーム内の案内表示や店舗には推定や演出を含みます。

## 国立温泉 湯楽の里

温泉棟・露天部分の張り出し・連絡通路は、国土交通省の[3D都市モデル（Project PLATEAU）国立市（2025年度）](https://www.geospatial.jp/ckan/dataset/plateau-13215-kunitachi-shi-2025)を加工して作成しました。[地理院地図](https://maps.gsi.go.jp/)の全国最新写真と標準地図で建物や駐車場の位置を照合しました。

館内は[公式の館内案内](https://www.yurakirari.com/kunitachi/floor/)、[施設紹介映像](https://www.youtube.com/watch?v=gqoOWiDovY8)、[くにたちの街紹介](https://kunimachi.jp/spot/yuranosato/)、[サウナ黙示録の訪問記](https://note.com/sauna_mokusiroku/n/nbe224767947d)を参考にゲーム用に再現しました。室内の寸法と配置は一部推定です。女湯の間取りは男湯を左右反転したものが基本です。

## 武蔵国分寺公園

[都立武蔵国分寺公園の公式案内](https://musashinoparks.com/kouen/about-musasikoku/)と[園内図](https://musashinoparks.com/wp/wp-content/themes/musashino/common/pdf/kouen/musashikokubunji_map2026.pdf)を参照しました。地形・樹木・園路は[東京都の点群とオルソ画像（2023年度、CC BY 4.0）](https://www.geospatial.jp/ckan/dataset/tokyopc-tama-2023)を加工し、建物と回廊の外形は[国土交通省 PLATEAU 国分寺市（2025年度）](https://www.geospatial.jp/ckan/dataset/plateau-13214-kokubunji-shi-2025)を加工しました。外周、池と道路の一部には [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータを利用しました。[この公園の加工済み地理データ](https://msrot.github.io/norimono-world/musashi-kokubunji/geodata.json)を [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供します。

施設の外観、階段の段数、植栽、備品の位置や地盤の高さには推定を含みます。[ブラウザー版の出典とライセンス](https://msrot.github.io/norimono-world/musashi-kokubunji/NOTICE.txt)

## その他の素材

環境マップは [Poly Haven](https://polyhaven.com/license)（CC0）、フォントは Noto Sans JP（SIL Open Font License 1.1）を使用しています。フォントの著作権表示と利用条件は同梱の NotoSansJP-OFL-1.1.txt をご覧ください。

実際の駅・施設とは異なる箇所があります。移動や避難の案内には使用できません。

## 沼津・三島の追加施設

現地の形状・配置・案内を検討する際の参考資料です。写真と原図は確認版に収録していません。

### 三島駅

- [JR東海の三島駅構内図](https://railway.jr-central.co.jp/station-guide/shinkansen/mishima/map.html)
- [新幹線の乗車位置](https://jr-central.co.jp/000044880.pdf#page=7)
- [JR東海リテイリング・プラス](https://www.jr-plus.co.jp/station/mishima/)
- [駅構内写真](https://ekilove.net/%E4%B8%89%E5%B3%B6%E9%A7%85_jr%E6%9D%B1%E6%B5%B7%E9%81%93%E7%B7%9A)
- [旧来の駅舎写真](https://www.uraken.net/rail/station/jrt/17.html)
- [現地映像の連続コマ](https://www.youtube.com/watch?v=iH__kApB4bQ)
- [別の訪問時の映像](https://www.youtube.com/watch?v=GpbPRn6tMEA)
- [ミトワみしまの施設案内](https://mitowa-mishima.jp/access/)
- [階別店舗図](https://mitowa-mishima.jp/shopguide/)
- [三島市の建物外観写真](https://www.city.mishima.shizuoka.jp/page/2408.html)
- [国土地理院の全国最新写真](https://maps.gsi.go.jp/development/ichiran.html#seamlessphoto)
- [PLATEAUの利用条件](https://www.mlit.go.jp/plateau/faq/)
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [OpenStreetMapの出典とライセンス](https://www.openstreetmap.org/copyright)

### 沼津仲見世商店街

- [組合の店舗配置図](https://www.numazu-nakamise.jp/wp/wp-content/uploads/2026/10/map20261024.pdf)
- [店舗一覧の外観写真](https://www.numazu-nakamise.jp/shop/)
- [商店街の沿革](https://www.numazu-nakamise.jp/about/)
- [沼津観光ポータルのロケ地資料](https://numazukanko.jp/fc/location/50013)
- [屋根を開けた様子](https://www.numa2.jp/archives/numazu.nakamise.20221129)
- [2026年3月の通り](https://www.numa2.jp/archives/archive/numazunakamise/numazu/20260309)
- [現地を南から北に進む映像](https://www.youtube.com/watch?v=J310rPh8-uQ&t=1008s)
- [満留八の店舗写真](https://www.numazu-nakamise.jp/shop/maruhachi/)
- [店内の紹介](https://tabelog.com/matome/31877/)
- [磯丸水産の開店時の写真](https://www.numa2.jp/archives/open/shop/gourmet/isomaru/20260609)
- [香香飯店の移転案内](https://china285.com/blog/post-591/)
- [店先の写真](https://www.numa2.jp/archives/shanshan/miteru/numazu/20260614)
- [旧店舗の閉店](https://china285.com/blog/post-870/)
- [旧マルサン書店](https://www.numa2.jp/shop.close.book.marusanshoten.20220531)
- [国土交通省 PLATEAU 沼津市 2021年度](https://assets.cms.plateau.reearth.io/assets/a5/88eb21-eb50-4b8f-9191-ba47313bdf7b/22203_numazu-shi_2021_citygml_4_op.zip)
- [国土地理院の全国最新写真](https://maps.gsi.go.jp/#18/35.1005/138.8576/)
- [OpenStreetMapの歩行者道](https://www.openstreetmap.org/way/126228874)
- [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)

### 千本浜公園と千本松原

- [沼津市の施設案内](https://city.numazu.shizuoka.jp/kurashi/sumai/park/kouen/kobetu/senbonhama.htm)
- [沼津市の文学碑マップ](https://www.city.numazu.shizuoka.jp/shisei/profile/bunkazai/bungaku/senbon.htm)
- [沼津観光ポータルの千本浜](https://numazukanko.jp/fc/location/50010)
- [地域の遊具紹介](https://www.numa2.jp/archives/senbonhamakouen-20220909)
- [静岡県の桜の案内](https://www.pref.shizuoka.jp/kurashikankyo/shizenkankyo/sakura/1057743/1058447/1058462.html)
- [地理院タイル](https://maps.gsi.go.jp/development/ichiran.html)
- [Project PLATEAU](https://www.mlit.go.jp/plateau/)
- [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)

### プラサ ヴェルデ

- [コンベンションぬまづの公式平面図](https://www.plazaverde.jp/uploads/convention_numazu.pdf)
- [キラメッセぬまづの公式平面図](https://www.plazaverde.jp/uploads/kiramesse_numazu.pdf)
- [ホールA図](https://www.plazaverde.jp/img/files/facilitie/01_01_hall_A.pdf)
- [ホールB図](https://www.plazaverde.jp/img/files/facilitie/02_01_halll_B.pdf)
- [展示イベントホールの図](https://www.plazaverde.jp/img/files/facilitie/06_multipurpose_hall.pdf)
- [市民サロン](https://www.plazaverde.jp/img/files/facilitie/07_salon.pdf)
- [市民ギャラリー](https://www.plazaverde.jp/img/files/facilitie/08_gallery.pdf)
- [会議室図](https://www.plazaverde.jp/img/files/facilitie/09_kiramesse_meeting_room.pdf)
- [沼津市の正面外観](https://www.city.numazu.shizuoka.jp/shisei/keikaku/station/shinchoku/utsurikawari/img/2-5.jpg)
- [施設ギャラリー](https://www.plazaverde.jp/organizer/facilitie/)
- [屋上緑化広場の写真](https://www.plazaverde.jp/img/visiter/facilitie/img_facilitie_guide_05.jpg)
- [駐車場の案内図](https://www.plazaverde.jp/img/files/access/parking.pdf)
- [ホテル公式案内](https://www.daiwaroynet.jp/numazu/facilities/)
- [ホテルのパンフレット](https://www.daiwaroynet.jp/numazu/assets/hotel_brochure.pdf)
- [Project PLATEAU](https://www.mlit.go.jp/plateau/)
