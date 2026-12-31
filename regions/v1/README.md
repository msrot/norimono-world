# 国立から沼津方面へ広がる地域データ

対応するアプリは、オンラインでワールドを開くと [地域の一覧](index.json) を確認します。地図で見る場所や移動先に応じて [地域のファイル](objects/) を取得します。手動でフォルダーをコピーする必要はありません。

## 収録範囲

地域データの第14版は、従来の国立周辺の外側にある西側4区画と、富士山・沼津方面の208区画を収録しています。1区画は4,096 m四方です。行政区域と収録範囲は一致しません。山中湖や箱根を越えて沼津港へ続く地形のほか、道路、線路、建物や海岸線を収録しています。駅の内装や列車の運行、ファストトラベル先は別のデータです。

第14版では、[狩野川・御成橋の施設](../../v3/README.md#狩野川御成橋)に合わせて、御成橋とあゆみ橋の周辺の地面と水域の区別を調整しました。変更は沼津駅と同じ1区画で、ほかの211区画は第13版のままです。

第13版では沼津港の岸壁や水面から地面が突き出さないように、沼津港周辺の地形と水域を調整しました。周辺の建物や道路の区画データはそのままです。[沼津港の施設データ](../../v3/README.md#沼津港とその周辺)も公開しています。

地形は64 m間隔で標本化し、国立駅付近を原点に座標を変換しました。建物は輪郭を近似し、道路は幅を推定して交差点をつないでいます。地図を縮小すると細い道を省略します。ゲーム向けに簡略化しており、道路案内や測量には使えません。

## 配布と出典

- 道路、鉄道、建物、土地利用、海岸線、水域、地名には [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) のデータを使用しました。加工した地理データベースを [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供します。このフォルダーの `index.json` と `objects/` に、追加地域の機械可読データをすべて収録しています。
- 南西側208区画には Geofabrik の [中部地方](https://download.geofabrik.de/asia/japan/chubu.html) と [関東地方](https://download.geofabrik.de/asia/japan/kanto.html) の2026年12月30日分を、西側4区画には同年12月18日分を使いました。
- 地形と地表の色は [地理院タイル（国土地理院）](https://maps.gsi.go.jp/development/ichiran.html) の[標高タイル DEM10B](https://maps.gsi.go.jp/development/demtile.html) と全国最新写真（シームレス）を加工しました。
- 沼津港の展望水門は [沼津市の観光案内](https://numazukanko.jp/spot/10020) と [沼津市の写真ライブラリー](https://www.city.numazu.shizuoka.jp/photolibrary/numazuport/index.htm) を参考に立体化しました。参考写真は収録していません。

[ゲームのダウンロード](https://msrot.github.io/norimono-world/#download-android)　[全体の出典と利用条件](../../CREDITS.md)
