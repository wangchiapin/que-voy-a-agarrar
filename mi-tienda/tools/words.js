// id|繁|简|es|en
module.exports=`
autodoor|自動門|自动门|puerta automática|automatic door
donation|捐款箱|捐款箱|caja de donaciones|donation box
teaegg|茶葉蛋|茶叶蛋|huevo cocido en té|tea egg
oden|關東煮|关东煮|oden|oden
hotdog|熱狗|热狗|salchicha|hot dog
coffee|咖啡機|咖啡机|cafetera|coffee machine
cigarette|香菸|香烟|cigarrillos|cigarettes
parcel|包裹|包裹|paquete|parcel
gondola|貨架|货架|estante|store shelf
instant|泡麵|泡面|sopa instantánea|instant noodles
cookie|餅乾|饼干|galletas|cookies
chips|洋芋片|洋芋片|papas fritas de bolsa|potato chips
candy|糖果|糖果|dulces|candy
chocolate|巧克力|巧克力|chocolate|chocolate
bread|麵包|面包|pan|bread
battery|電池|电池|pilas|battery
mask|口罩|口罩|cubrebocas|face mask
water|礦泉水|矿泉水|agua mineral|mineral water
milk|牛奶|牛奶|leche|milk
soda|汽水|汽水|refresco|soda
juice|果汁|果汁|jugo|juice
tea|茶|茶|té|tea
beer|啤酒|啤酒|cerveza|beer
chiller|冷藏櫃|冷藏柜|refrigerador abierto|open chiller
riceball|飯糰|饭团|bola de arroz|rice ball
sandwich|三明治|三明治|sándwich|sandwich
bento|便當|便当|comida para llevar|boxed meal
salad|沙拉|沙拉|ensalada|salad
pudding|布丁|布丁|flan|pudding
yogurt|優格|优格|yogur|yogurt
freezer|冰櫃|冰柜|congelador|freezer
icecream|冰淇淋|冰淇淋|helado|ice cream
atm|提款機|提款机|cajero automático|ATM
kiosk|繳費機|缴费机|máquina de pagos|payment kiosk
copier|影印機|影印机|fotocopiadora|copier
toilet|廁所|厕所|baño|restroom
camera|監視器|监视器|cámara de seguridad|security camera
poster|海報|海报|cartel|poster
basket|購物籃|购物篮|canasta|shopping basket
signboard|招牌|招牌|letrero|shop sign
counter|櫃台|柜台|mostrador|counter
register|收銀機|收银机|caja registradora|cash register
coins|零錢|零钱|monedas|coins
money|鈔票|钞票|billetes|banknotes
receipt|發票|发票|factura|receipt
bag|塑膠袋|塑胶袋|bolsa de plástico|plastic bag
straw|吸管|吸管|popote|straw
table|餐桌|餐桌|mesa|table
stool|圓凳|圆凳|banco|stool
drinkfridge|飲料櫃|饮料柜|refrigerador de bebidas|drink cooler
apron|圍裙|围裙|delantal|apron
window|窗戶|窗户|ventana|window
scooter|機車|机车|motoneta|scooter
umbrella|雨傘|雨伞|paraguas|umbrella
trash|垃圾桶|垃圾桶|basurero|trash can
recycle|回收桶|回收桶|bote de reciclaje|recycling bin
plant|盆栽|盆栽|planta en maceta|potted plant
clock|時鐘|时钟|reloj de pared|wall clock
ac|冷氣|冷气|aire acondicionado|air conditioner
micro|微波爐|微波炉|horno de microondas|microwave
tissue|衛生紙|卫生纸|papel higiénico|toilet paper
toothbrush|牙刷|牙刷|cepillo de dientes|toothbrush
toothpaste|牙膏|牙膏|pasta de dientes|toothpaste
r_cashier|櫃台區|柜台区|zona de caja|checkout area
r_shop|賣場|卖场|pasillos|shop floor
r_seat|座位區|座位区|zona de mesas|seating area
r_front|騎樓|骑楼|soportal|arcade walkway
`.trim().split('\n').map(l=>{const [id,t,s,es,en]=l.split('|');return {id,t,s,es,en}});
