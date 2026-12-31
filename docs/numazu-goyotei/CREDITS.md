# 沼津御用邸記念公園のモデルと参考資料

実在の公園をもとに制作したゲーム用の立体モデルです。西附属邸と東附属邸、歴史民俗資料館、門、茶室、園路、海岸などを、図面や空中写真と照合しています。建物の高さ、間仕切りや建具、植栽、調度品、展示の配置、通路には推定とゲーム用の調整が含まれます。防空壕跡などは外観を表現しています。現地での移動、バリアフリー経路や公開範囲は公園の案内をご確認ください。

## 樹木

園内の木1,367本はゲームの共通樹木 tree.deciduous 1.1.0 を使い、位置、樹高、枝張りを調整しています。海岸林には針葉の表現を重ねました。根上がりの松は [西附属邸の正門付近で撮影された写真](https://www.fuji3po.com/numazu/tourist/imperial1.html) を参考に、地表を横に走る根と支根を個別に作りました。樹種や根の形は実測に基づくものではありません。

## 建物と庭園

- 国土交通省の [3D都市モデル 沼津市（2021年度）](https://www.geospatial.jp/ckan/dataset/plateau-22203-numazu-shi-2021) から建物の外形と高さを取り出し、ゲーム座標に変換して平面図を位置合わせしました。[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) が適用されます。
- 沼津市の [全体配置図](https://www.city.numazu.shizuoka.jp/shisei/keikaku/various/kyugoyoutei_seibi/pdf/1-3.pdf#page=27)、[記念誌の平面図](https://www.city.numazu.shizuoka.jp/kurashi/shisetsu/goyotei/kinenshi/kinenshi.pdf#page=48)、[東附属邸の利用案内](https://www.city.numazu.shizuoka.jp/kurashi/shisetsu/goyotei/higashi/riyou.htm)、[樹木分布図](https://www.city.numazu.shizuoka.jp/shisei/keikaku/various/kyugoyoutei_seibi/pdf/kanmatsu.pdf#page=9) を参照しました。通路を確保し、樹木の密度を調整しました。
- [公園の施設案内](https://numazu-goyotei.com/facilities/) と [沼津市の映像資料](https://www.city.numazu.shizuoka.jp/photolibrary/movie/index.htm) を参考にしました。元の写真や映像は収録していません。
- 国土地理院の [地理院地図・空中写真](https://maps.gsi.go.jp/#18/35.07104/138.87333/) で海岸、敷地の境界、進入路や園内の配置を確認しました。

## 地理データ

海岸線、道路、公園などに [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) の地物を加工して使用しました。[加工した地理データ](survey.json.gz) は [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) で提供しています。gzip を展開すると、基準点 origin と相対座標 geometry を含む features 配列が入っています。座標は西・南を正とするメートル単位です。

周囲の道路、家屋、土地利用、水際は、[ゲームの地域データ](https://github.com/msrot/norimono-world/tree/main/regions/v1) から共通プログラムで生成しています。道路幅、屋根や窓の形、外壁の色、街路の植栽は縮尺に合わせた表現です。公開用のミニチュアには、旧版でも同じ街並みを表示できるよう、生成した形状を含めています。

## ブラウザー表示

Three.js r176 を使用しています。MIT ライセンスの表示は index.html の末尾に収録しています。画面は本モデルをブラウザーと Windows の試遊版で描画したものです。
