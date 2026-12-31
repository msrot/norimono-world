# あわしまマリンパークの制作資料

## 敷地・建物・標高

- 国土交通省 [3D都市モデル 沼津市 2021](https://www.geospatial.jp/ckan/dataset/plateau-22203-numazu-shi-2021) のCityGML 4区画を [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) に基づき加工しました。建物の外形・向き・高さの参照に使い、施設ごとに屋根、開口部、室内などを作図しています。
- [地理院タイル](https://maps.gsi.go.jp/development/ichiran.html) の全国最新写真を参照し、[標高タイル](https://maps.gsi.go.jp/development/demtile.html) を加工しました。空中写真72枚分の範囲、標高タイル4枚分の範囲を使っています。桟橋、建物、参道の足元には歩行用の高さ調整があります。
- 地物・海岸線・道路・参道は [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータに基づきます。元の地物データと改変部分のデータベースには [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) が適用されます。[参照範囲](https://www.openstreetmap.org/#map=16/35.0334/138.8890) の座標をゲーム内の局所座標に変換し、島の輪郭と遊歩道を補正しました。
- 背景には、くにたちワールドの地域データの地形、建物、道路と共通描画処理を使いました。

## 園内の見た目

- [あわしまマリンパーク公式園内図](https://www.marinepark.jp/map/) と [園内の楽しみ方](https://www.marinepark.jp/enjoy/) で、施設同士の位置関係と名称を確認しました。
- [島の空撮](https://www.youtube.com/watch?v=hvU8UGbAxNk) と [淡島ホテル](https://awashimahotel.com/) の映像を外観の参考にしました。
- 水族館と屋外展示は [飼育員による展示紹介](https://www.marinepark.jp/1709/) と [アザラシの紹介](https://www.marinepark.jp/1134/) を参照しました。
- 西伊豆鉄道「船で行く水族館…あわしまマリンパークを訪れてみた！」の [前編](https://nishiizurailway.aomidomemo.com/awashima-marine-park-1/) と [後編](https://nishiizurailway.aomidomemo.com/awashima-marine-park-2/) を、連絡船、桟橋、大水槽、神社、ロックテラス、トンネル、獅子岩の参考にしました。

現地の写真・動画は参照に限りました。配布用モデルに写真や映像そのものを収録していません。展示の配置、通路幅、岩の造形、樹木、船の位置・航路には推定と演出が含まれます。施設の運営者や自治体が制作した案内図ではありません。

ブラウザ表示には Three.js 0.176.0 を使用しています。ライセンスはブラウザ版の「この模型について」から確認できます。

[加工した地理データ](https://msrot.github.io/norimono-world/awashima/survey.json.gz) は ODbL 1.0 に基づき提供します。展開すると、基準点からの座標、海岸線、遊歩道、建物、標高の参照値、入力ファイルのハッシュを確認できます。
