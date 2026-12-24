STIL=("Highly detailed realistic dark fantasy oil painting, photorealistic textures, deep black shadows, chiaroscuro, palette of deep indigo, midnight teal, burnished gold and amber firelight, "
"volumetric light, atmospheric haze, film still, wide cinematic composition. All stones are blank and weathered without inscriptions. Not a cartoon, nothing modern. No text, no letters, no watermark.")
OS="19th century Ottoman Balkan"
# ad: (örnek görsel, sahne)
N="2026-12-19-nusaybin-cinleri/img/";B="2026-12-04-barnabas/img/"
P=dict(
c01_kasaba=(N+"h01_tepe","A 19th century Ottoman Balkan town of white timber-framed houses with red tiled roofs climbing a steep river gorge at dusk, one mosque minaret, villagers hurrying home and closing wooden shutters, last orange light under dark storm clouds"),
c02_kapi=(N+"h02_adam","Interior of a dark old Ottoman house at night, a frightened family huddled around one oil lamp staring at a bolted wooden door, a long shadow seeping under the door"),
c03_kiler=(N+"h17_buluntu","A ransacked old kitchen pantry at dawn, overturned clay jars, spilled flour mixed with oil, honey and soil on the wooden floor, a tipped copper bowl, eerie morning light through a small window"),
c04_yorgan=(N+"h02_adam","An old Ottoman bedroom torn apart at night, slashed floor mattresses, quilts and pillows, white feathers floating in the air, lit only by one candle, no electric lamps, open wooden closet, a man in a fez standing shocked in the doorway"),
c05_comlek=(N+"h15_kacis","Clay pots, plates and stones flying through the air by themselves inside a dark old stone courtyard at night, two villagers shielding their faces, no attacker visible, moonlight and dust"),
c06_agirlik=(N+"h11_yalniz","A man lying in bed at night in an old Ottoman room, terrified, pressed down by a huge formless black shadow looming above him, a single candle flickering"),
c07_gazete=(B+"i09_liste","Still life with no people, close up of an old yellowed 1830s newspaper sheet with blurred illegible columns on a dark wooden desk, beside a brass inkwell, a reed pen, a wax seal and a burning candle, Istanbul domes and minarets through the window at night"),
c08_kacis=(N+"h10_aile","Families of an old Ottoman Balkan town fleeing at night on a cobbled street with bundles, an ox cart and lanterns, looking back in fear at dark empty houses"),
c09_meclis=(B+"i07_alimler","Ottoman town elders with turbans and fezzes sitting in a circle in a lamplit coffeehouse, whispering gravely, one pointing toward the window, moon outside"),
c10_hortlak=(N+"h08_mezarlar","An old Ottoman cemetery at night with tall leaning old Ottoman gravestones, tall narrow stone slabs carved with a stone turban on top in thick fog, a dark hunched silhouette in a tattered long burial shroud rising from behind a gravestone, pale glowing eyes, moonlight, no gore"),
c11_nikola=(N+"h19_yolcular","A weathered 50 year old Bulgarian peasant man with a thick grey moustache, wearing a round black sheepskin kalpak fur cap and a long dark wool coat, walking into an old town at dusk holding a small round painted wooden board under his arm, townspeople watching from doorways"),
c12_pazarlik=(B+"i07_alimler","Close view of a wooden table in a lamplit old inn, a leather pouch spilling silver Ottoman coins, a weathered 50 year old Bulgarian peasant man with a thick grey moustache, wearing a round black sheepskin kalpak fur cap and a long dark wool coat shaking hands with a town elder wearing a turban"),
c13_tahta=(B+"i02_kitap","Close up of a small round wooden board painted with a mysterious golden figure of a robed man, held in the weathered hands of a man in a dark coat, candlelight, magical glow"),
c14_yuruyus=(N+"h10_aile","A large crowd of Ottoman villagers with torches and lanterns following a weathered 50 year old Bulgarian peasant man with a thick grey moustache, wearing a round black sheepskin kalpak fur cap and a long dark wool coat through the gate of an old cemetery with old Ottoman gravestones, tall narrow stone slabs carved with a stone turban on top at night"),
c15_cevirme=(N+"h07_turbe","A weathered 50 year old Bulgarian peasant man with a thick grey moustache, wearing a round black sheepskin kalpak fur cap and a long dark wool coat standing among old Ottoman gravestones, tall narrow stone slabs carved with a stone turban on top at night, balancing a spinning round wooden board on the tip of his raised finger, golden light trails swirling around the board, crowd with torches behind"),
c16_iki_mezar=(N+"h08_mezarlar","Two tall old Ottoman gravestones with carved turbans standing side by side in a foggy cemetery at night, a beam of golden light falling on them, frightened villagers in the distance"),
c17_yeniceri=(N+"h13_ceza","Two fierce old Ottoman janissary soldiers with tall white felt hats and big moustaches, holding curved swords, standing in a burning street at night, menacing amber backlight and smoke"),
c18_kazma=(N+"h16_kazi","Villagers digging with pickaxes and shovels beside two old Ottoman gravestones, tall narrow stone slabs carved with a stone turban on top at night by lantern light, seen from a low angle, fog and flying soil"),
c19_acilan=(N+"h17_buluntu","View from inside an open grave looking up at night, horrified villagers with lanterns leaning over the edge covering their mouths, moon behind them, roots and soil on the sides"),
c20_gozler=(N+"kapak_zemin","Two glowing red eyes staring out of the pitch darkness of an old stone tomb at night, wisps of golden smoke, old Ottoman gravestones, tall narrow stone slabs carved with a stone turban on top around, no gore"),
c21_kazan=(N+"h07_turbe","A large black cauldron boiling over a wood fire in an old Ottoman cemetery at night, thick steam rising in the moonlight, silhouettes of villagers and a man in a round black sheepskin fur cap holding a wooden stake"),
c22_ates=(N+"h12_divan","A huge bonfire blazing in an old Ottoman cemetery at night, sparks rising to the sky, silhouettes of a crowd watching among old Ottoman gravestones, tall narrow stone slabs carved with a stone turban on top, an old hill town glowing in the background"),
c23_naip=(B+"i13_mahzen","An Ottoman judge with a white turban and grey beard writing a letter with a reed pen by candlelight in a wood-panelled room at night, glow of a distant fire through the window"),
c24_matbaa=(B+"i05_gazeteler","An 1830s Ottoman printing house at night, a big iron hand press, workers in red fezzes pulling freshly printed sheets hung on lines, warm lamplight"),
c25_kisla=(N+"h04_nisibis","The great janissary barracks of Istanbul in flames under cannon fire at dusk in 1826, cannons with smoke in the foreground, domes and minarets of Istanbul on the skyline"),
c26_padisah=(N+"h12_divan","Ottoman sultan seen from behind wearing a red fez and dark blue cloak standing at a tall palace window at night, looking over the Bosphorus and Istanbul"),
c27_tarihci=(B+"i07_alimler","A historian's desk at night with stacks of old Ottoman manuscripts, an open archive register, round glasses and a brass lamp, a scholar's hands turning a page"),
c28_edirne=(N+"h07_turbe","The Selimiye mosque of Edirne with four slender minarets at night in fog, seen from an old cemetery of old Ottoman gravestones, tall narrow stone slabs carved with a stone turban on top, full moon"),
c29_bilim=(B+"i14_laboratuvar","A quiet old anatomist's study at night, magnifying glass, old medical drawings of a hand, glass jars and a microscope on a dark desk, blue moonlight and warm lamp"),
c30_bos_sokak=(N+"h06_isiklar","An empty cobbled street of an old Ottoman Balkan town at midnight, one house door standing open to pure darkness, a fallen lantern still burning on the ground, fog"),
c31_kulkedi=(N+"h14_sabah","Dawn over an old Ottoman cemetery, a smouldering heap of ash between two empty graves, a lone man in a round black sheepskin fur cap walking away into golden mist"),
c32_karakoncolos=(N+"h05_cinler","A snowy Anatolian mountain village on a stormy winter night, a tall hairy horned shadow creature with glowing eyes standing among the trees at the edge of the lantern light, one lit window"),
kapak1=(N+"kapak_zemin","A weathered 50 year old Bulgarian peasant man with a thick grey moustache, wearing a round black sheepskin kalpak fur cap and a long dark wool coat standing on the right side, spinning a glowing golden round wooden board on his fingertip, old Ottoman gravestones, tall narrow stone slabs carved with a stone turban on top behind him under the full moon, the left half of the picture is empty dark indigo night fog"),
kapak2=(N+"kapak_zemin","An open grave between two stone-turbaned Ottoman Ottoman gravestones on the right side at night, two burning red eyes glowing inside the darkness, golden smoke rising, the left half of the picture is empty dark indigo night sky"),
kapak3=(N+"kapak_zemin","A tall undead Ottoman janissary silhouette with a tall white felt hat and glowing amber eyes rising from fog behind gravestones on the right side at night, villagers with torches small in the distance, the left half of the picture is empty dark indigo night fog, no gore"),
)

INSANSIZ={"c03_kiler","c07_gazete","c13_tahta","c16_iki_mezar","c20_gozler","c25_kisla","c27_tarihci","c28_edirne","c29_bilim","c30_bos_sokak","c32_karakoncolos","kapak2"}
KIYAFET=" The people wear authentic 1830s Ottoman Balkan clothing with turbans or fezzes, wide sashes, vests and baggy trousers."
P={k:(r,t+("." if k in INSANSIZ else "."+KIYAFET)) for k,(r,t) in P.items()}
A_="a weathered 50 year old Bulgarian peasant man with a thick grey moustache, wearing a round black sheepskin kalpak fur cap and a long dark wool coat"
J="an old Ottoman janissary ghost with a pale gaunt face, thick white moustache and glowing amber eyes, wearing a white cloth janissary börk headdress whose long felt flap folds backward and hangs down behind his neck, with a brass plate on the forehead, and a tattered dark red kaftan"
P.update({
"c12_pazarlik":(None,"Close view of a wooden table in a dark old inn lit only by one candle on the table, a leather pouch spilling silver coins, "+A_+" shaking hands with a town elder wearing a white turban, no ceiling lamp."),
"c13_tahta":(None,"Close up of a round flat old wooden board painted with a faded simple dark silhouette of a standing horseman, held by the weathered hands of a man in a dark coat, warm firelight from the side, faint golden glow around the edge. No candle."),
"c26_padisah":(None,"A single Ottoman sultan alone, seen from behind, wearing a red fez and a dark blue cloak with gold embroidery, standing at a tall arched palace window at night in an empty palace room, looking over the Bosphorus water and the domes of Istanbul. Only one person."),
"kapak2":(None,"An open dark grave pit in the ground on the right side of the picture at night, two burning red eyes staring up from the darkness inside the pit, an old Ottoman gravestone with a carved stone turban standing behind it, golden smoke rising from the pit, full moon. The left half of the picture is empty dark indigo night fog."),
"kapak3":(None,"Close portrait from the chest up on the right side of the picture: "+J+", rising from fog among old gravestones at night, golden backlight. The left half of the picture is empty dark indigo night fog."),
})
_n=A_+", standing among old Ottoman gravestones at night, spinning a glowing golden round wooden board on the tip of his raised finger, big full moon behind him, torches far in the fog"
P.update({
"shorts_kapak":(None,"Tall vertical picture. The upper half is only empty dark indigo night sky with fog and a full moon. In the lower half of the picture: "+_n+"."),
"podcast_kapak":(None,"Square picture. The upper quarter is only empty dark night sky. In the middle: "+_n+". His head is in the center of the picture."),
"c13_tahta":(None,"Close up of a round flat old wooden board with a crude faded folk painting of an old Ottoman horseman wearing a big round turban on a horse, held by the weathered hands of a man in a dark coat, warm firelight from the side. No candle. No brimmed hat."),
})
OLCU={"shorts_kapak":(576,1024),"podcast_kapak":(768,768)}
