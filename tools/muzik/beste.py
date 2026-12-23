import sys,time,os,torch
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/repo")
torch.set_num_threads(4)
from acestep.handler import AceStepHandler
from acestep.inference import GenerationParams,GenerationConfig,generate_music
R=os.path.dirname(os.path.abspath(__file__))
T={
"ogretici":dict(bpm=118,keyscale="C major",caption="playful modern children's pop instrumental, bouncy and curious, catchy marimba and pizzicato hook, bright plucky synth, ukulele strums, finger snaps and hand claps, round funky bass, crisp light electronic drums, sparkling risers, sense of discovery and excitement, cheerful, fresh, clean polished production, no vocals",
 lyrics="[Intro - playful pizzicato]\n\n[Instrumental - bouncy marimba hook]\n\n[Build - claps and risers]\n\n[Instrumental - full groove, excited]\n\n[Outro]"),
"masal":dict(bpm=112,keyscale="G major",caption="playful magical children's storybook groove, bouncy ukulele and glockenspiel hook, cheeky pizzicato plucks, toy piano, playful recorder melody, light hand percussion and shaker, soft modern beat with finger snaps, sparkly magic chimes, mischievous, curious, exciting little adventure, steady lively groove from start to end, small cute ensemble, fresh modern kids production, no vocals",
 lyrics="[Intro - magic chimes]\n\n[Instrumental - bouncy ukulele and glockenspiel hook]\n\n[Instrumental - playful recorder melody, snaps]\n\n[Instrumental - main hook, lively]\n\n[Outro]"),
"yaratici":dict(bpm=124,keyscale="D major",caption="energetic happy kids electro funk instrumental, inventive and quirky, chopped plucky synths, toy piano riffs, slap bass, stomps and claps, playful bleeps, whistle hook, bright brass stabs, feel-good groove, building excitement, creative workshop energy, colorful, fresh modern pop production, no vocals",
 lyrics="[Intro - quirky toy piano]\n\n[Instrumental - funky groove, whistle hook]\n\n[Build - claps and bleeps]\n\n[Instrumental - energetic drop, brass stabs]\n\n[Outro]")}
SFX="isolated sound effect, clean close-up field recording, realistic, dry, no music, no melody, no vocals, silence between sounds"
for k,c in {
 "y1":(108,"C major","quirky inventor workshop instrumental, playful acoustic toy orchestra, found-object percussion, wooden blocks, ticking clockwork, kalimba and marimba ostinato, bouncy upright bass, cheeky bassoon and clarinet melody, tiny bells, spoons and jar taps, curious, imaginative, exciting build, handmade, animated cartoon score, small ensemble, no vocals"),
 "y2":(116,"F major","joyful circus-like craft time instrumental, bouncy tuba and pizzicato strings, xylophone melody, woodblock clip clop, slide whistle, kazoo, playful accordion, brushed snare, comic cartoon fun, inventive, lively, surprising little stops, acoustic organic kids adventure music, no vocals"),
}.items(): T[k]=dict(bpm=c[0],keyscale=c[1],caption=c[2],lyrics="[Intro]\n\n[Instrumental - main playful theme]\n\n[Instrumental - livelier, new instruments join]\n\n[Instrumental - main theme, full]\n\n[Outro]")
for k,c in {"inek":"a cow mooing","kopek":"a small dog barking, woof woof","esek":"a donkey braying hee-haw","aslan":"a lion roaring, deep growl","kurbaga":"a frog croaking ribbit","horoz":"a rooster crowing cock-a-doodle-doo","civciv":"baby chicks chirping cheep cheep","su":"water splash, someone jumping into a puddle"}.items():
    T["s_"+k]=dict(caption=c+", "+SFX,lyrics="[Instrumental]")
for k,(c,l) in {"inek":("farm field recording, cow mooing loudly, animal vocalization, foley, spoken word interlude","[Cow mooing]\nMooooo\nMoooooo"),
 "kopek":("dog barking field recording, animal vocalization, foley skit","[Dog barking]\nWoof woof\nWoof woof woof"),
 "esek":("donkey braying field recording, animal vocalization, farm foley skit","[Donkey braying]\nHee haw\nHee haw hee haw"),
 "horoz":("rooster crowing at dawn, field recording, animal vocalization, farm foley skit","[Rooster crowing]\nCock a doodle doo"),
 "kurbaga":("frogs croaking at a pond at night, nature field recording, foley","[Frog croaking]\nRibbit ribbit"),
 "aslan":("lion roaring, wild animal field recording, deep growl, foley","[Lion roaring]\nRoaaaar")}.items(): T["h_"+k]=dict(caption=c,lyrics=l,HAYVAN=1)
E=", single short cartoon stinger, rich detailed acoustic texture, clean studio recording, then silence, no beat, no vocals"
for k,c in {"sihir":"shimmering magic wand sparkle, mark tree bar chimes glissando going up, celesta twinkle","zipla":"cartoon jump, springy jaw harp boing with rising slide whistle","kos":"cartoon fast running feet, rapid bongo drum roll patter, light and quick","adim":"cartoon tiptoe footsteps, slow pizzicato double bass and woodblock steps","alkis":"small group of children cheering and clapping happily, short applause","ding":"bright glockenspiel two-note success chime"}.items(): T["e_"+k]=dict(caption=c+E,lyrics="[Instrumental]")
def main(isler,sure):
    h=AceStepHandler();t=time.time();print(h.initialize_service(project_root=R+"/repo",config_path="acestep-v15-turbo",device="cpu")[1],round(time.time()-t),flush=True)
    h.model=h.model.to(torch.bfloat16);h.dtype=torch.bfloat16;h.text_encoder=h.text_encoder.to(torch.bfloat16);h.vae=h.vae.float();import gc;gc.collect()
    for a in isler:
        ad,tohum=a.split(":");t=time.time()
        p=GenerationParams(**{k:v for k,v in T[ad].items() if k!='HAYVAN'},instrumental='HAYVAN' not in T[ad],duration=(sure if ad[1]!='_' else 10),inference_steps=8,shift=3.0,seed=int(tohum),thinking=False,use_cot_metas=False,use_cot_caption=False,use_cot_language=False)
        d=f"{R}/cikti/{ad}_{tohum}";os.makedirs(d,exist_ok=True)
        def kaydet(z,*k,**kk):
            torch.save(z.float().clone(),f"{R}/cikti/{ad}_{tohum}.pt"); return torch.zeros(1,2,48000)
        h.tiled_decode=kaydet
        r=generate_music(h,None,p,GenerationConfig(batch_size=1,use_random_seed=False,seeds=[int(tohum)],audio_format="flac"),save_dir=d)
        print("SONUC",a,r.success,r.error,[x["path"] for x in r.audios],round(time.time()-t),"sn",flush=True)
main(sys.argv[2:],float(sys.argv[1]))
