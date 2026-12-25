// id|繁|简|es|en
module.exports=`
signboard|招牌|招牌|letrero|shop sign
menu|菜單|菜单|menú|menu
ordersheet|點菜單|点菜单|hoja de pedido|order slip
counter|櫃台|柜台|mostrador|counter
register|收銀機|收银机|caja registradora|cash register
coins|零錢|零钱|monedas|coins
money|鈔票|钞票|billetes|banknotes
receipt|發票|发票|factura|receipt
bag|塑膠袋|塑胶袋|bolsa de plástico|plastic bag
togo|便當盒|便当盒|caja para llevar|takeout box
straw|吸管|吸管|popote|straw
table|餐桌|餐桌|mesa|table
stool|圓凳|圆凳|banco|stool
holder|筷子筒|筷子筒|portapalillos|chopstick holder
soysauce|醬油|酱油|salsa de soya|soy sauce
chili|辣椒醬|辣椒酱|salsa picante|chili sauce
vinegar|醋|醋|vinagre|vinegar
toothpick|牙籤|牙签|palillo de dientes|toothpick
drinkfridge|飲料櫃|饮料柜|refrigerador de bebidas|drink cooler
souppot|湯鍋|汤锅|olla para sopa|soup pot
wok|炒菜鍋|炒菜锅|wok|wok
steamer|蒸籠|蒸笼|vaporera de bambú|bamboo steamer
gas|瓦斯桶|瓦斯桶|tanque de gas|gas cylinder
apron|圍裙|围裙|delantal|apron
braised|滷肉飯|卤肉饭|arroz con cerdo estofado|braised pork rice
noodle|牛肉麵|牛肉面|sopa de fideos con res|beef noodle soup
dumpling|水餃|水饺|dumplings|dumplings
egg|滷蛋|卤蛋|huevo estofado|braised egg
greens|燙青菜|烫青菜|verduras hervidas|blanched greens
meatball|貢丸湯|贡丸汤|sopa de albóndigas de cerdo|pork ball soup
tofu|豆腐|豆腐|tofu|tofu
window|窗戶|窗户|ventana|window
boba|珍珠奶茶|珍珠奶茶|té de leche con perlas|bubble tea
scooter|機車|机车|motoneta|scooter
fridge|冰箱|冰箱|refrigerador|refrigerator
stove|瓦斯爐|瓦斯炉|estufa de gas|gas stove
hood|抽油煙機|抽油烟机|campana extractora|range hood
sink|水槽|水槽|fregadero|kitchen sink
ricecooker|電鍋|电锅|olla arrocera|rice cooker
knife|菜刀|菜刀|cuchillo de cocina|kitchen knife
board|砧板|砧板|tabla de cortar|cutting board
turner|鍋鏟|锅铲|espátula|spatula
bowl|碗|碗|tazón|bowl
plate|盤子|盘子|plato|plate
cup|杯子|杯子|taza|cup
chopsticks|筷子|筷子|palillos|chopsticks
spoon|湯匙|汤匙|cuchara|spoon
tissue|衛生紙|卫生纸|papel higiénico|toilet paper
fan|電風扇|电风扇|ventilador|electric fan
ac|冷氣|冷气|aire acondicionado|air conditioner
clock|時鐘|时钟|reloj de pared|wall clock
calendar|月曆|月历|calendario|calendar
trash|垃圾桶|垃圾桶|basurero|trash can
plant|盆栽|盆栽|planta en maceta|potted plant
tv|電視|电视|televisor|television
umbrella|雨傘|雨伞|paraguas|umbrella
r_kitchen|廚房|厨房|cocina|kitchen
r_dining|用餐區|用餐区|zona de mesas|dining area
r_front|騎樓|骑楼|soportal|arcade walkway
`.trim().split('\n').map(l=>{const [id,t,s,es,en]=l.split('|');return {id,t,s,es,en}});
