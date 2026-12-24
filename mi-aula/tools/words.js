// id|繁|简|es|en
module.exports=`
blackboard|黑板|黑板|pizarrón|blackboard
chalk|粉筆|粉笔|tiza|chalk
eraser_board|板擦|板擦|borrador de pizarrón|board eraser
platform|講台|讲台|tarima|teacher's platform
lectern|講桌|讲桌|mesa del podio|lectern
mic|麥克風|麦克风|micrófono|microphone
projector|投影機|投影机|proyector|projector
screen|布幕|布幕|pantalla de proyección|projection screen
pa|喇叭|喇叭|bocina|loudspeaker
timetable|課表|课表|horario|class timetable
bulletin|公佈欄|公布栏|periódico mural|bulletin board
tdesk|辦公桌|办公桌|escritorio del maestro|teacher's desk
sdesk|課桌|课桌|pupitre|student desk
workbook|作業本|作业本|cuaderno de tareas|homework notebook
exam|考卷|考卷|examen|exam paper
pencilcase|鉛筆盒|铅笔盒|estuche|pencil case
pencil|鉛筆|铅笔|lápiz|pencil
eraser|橡皮擦|橡皮擦|goma de borrar|eraser
ruler|尺|尺|regla|ruler
scissors|剪刀|剪刀|tijeras|scissors
glue|膠水|胶水|pegamento|glue
tape|膠帶|胶带|cinta adhesiva|tape
colorpencils|色鉛筆|色铅笔|lápices de colores|colored pencils
bottle|水壺|水壶|botella de agua|water bottle
lunchbox|便當盒|便当盒|lonchera|lunch box
glasses|眼鏡|眼镜|lentes|glasses
light|電燈|电灯|luz|light
locker|置物櫃|置物柜|casillero|locker
dustpan|畚箕|畚箕|recogedor|dustpan
recycle|回收桶|回收桶|bote de reciclaje|recycling bin
rag|抹布|抹布|trapo|cleaning cloth
fishtank|魚缸|鱼缸|pecera|fish tank
extinguisher|滅火器|灭火器|extintor|fire extinguisher
chair|椅子|椅子|silla|chair
clock|時鐘|时钟|reloj de pared|wall clock
window|窗戶|窗户|ventana|window
curtain|窗簾|窗帘|cortina|curtain
door|門|门|puerta|door
bookcase|書櫃|书柜|librero|bookcase
broom|掃把|扫把|escoba|broom
mop|拖把|拖把|trapeador|mop
trash|垃圾桶|垃圾桶|basurero|trash can
bucket|水桶|水桶|cubeta|bucket
globe|地球儀|地球仪|globo terráqueo|globe
plant|盆栽|盆栽|planta en maceta|potted plant
water|飲水機|饮水机|dispensador de agua|water dispenser
basin|洗手台|洗手台|lavabo|washbasin
ac|冷氣|冷气|aire acondicionado|air conditioner
fan|電風扇|电风扇|ventilador|electric fan
calendar|月曆|月历|calendario|calendar
schoolbag|書包|书包|mochila|school bag
book|書|书|libro|book
pen|筆|笔|bolígrafo|pen
jacket|外套|外套|chaqueta|jacket
umbrella|雨傘|雨伞|paraguas|umbrella
mirror|鏡子|镜子|espejo|mirror
r_class|教室|教室|aula|classroom
r_hall|走廊|走廊|pasillo|hallway
`.trim().split('\n').map(l=>{const [id,t,s,es,en]=l.split('|');return {id,t,s,es,en}});
