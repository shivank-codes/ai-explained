import os
t=open("src/template.html").read()
def opener(n, extra_joke):
    rows=[
     ("me",f"Hey {n}! Had your chai yet? ☕ What's for dinner tonight? 😋","8:50"),
     ("in","Just had it 😊 Thinking of making something nice. And don't forget, the Zara sale starts this weekend 🛍️","8:51"),
     ("me","Zara again?! 😅 Last time it was gold, before that diamonds 💍","8:52"),
     ("in","Hehe, gold and diamonds are investments. Zara is self-care 😌 Anyway, did you watch yesterday's episode of our serial? 📺","8:53"),
     ("me","Not yet 🙈 It can wait, I learnt something interesting today. Want to hear it, like a story over chai?","8:54"),
     ("in","Is it one of your long boring tech things? 😏 You were muttering \"inference, tokens, TFLOPs\" all day, I thought you started a new religion 😭","8:55"),
     ("me","No boring, promise! 🤞 It is about how AI like ChatGPT works behind the scenes. I will explain it with daily life examples: Zara queues, kitchens, jewellery 😄","8:56"),
     ("in",f"Okay okay, tell me. {extra_joke}","8:57"),
     ("me","Deal 🤝 Scroll down and read at your own pace.{JAVA}","8:58"),
    ]
    out='<div class="chip">TODAY</div>\n'
    for side,txt,tm in rows:
        who="Shivank 🤓" if side=="me" else "{WHO}"
        out+=f'\n    <div class="row {side}"><div class="msg"><span class="who">{who}</span>\n      {txt}<span class="time">{tm}</span></div></div>\n'
    return out

people={
 "vatika":dict(n="Vatika",WHO="Vatika 💛",TITLE="Vatika's AI Class 🎓 (in a chat)",
   STATUS="online · Shivank is nerding out",
   joke="But if I fall asleep, you are doing the dishes 😤",
   JAVA="<br>You are a <b>Java backend developer</b>, so you already know 80% of this. I will translate the rest into your world. ☕",
   R5CHIP="ROUND 5: THE BACKEND (YOUR HOME TURF!)",
   R5Q="Ohh, now we're talking. What happens on the backend when I hit send?",
   R5A="A typical design (I don't know their exact internals) looks like a pipeline you already know:",
   BYE="And yes, I am still doing the dishes 🍽️😅"),
 "priyanshi":dict(n="Priyanshi",WHO="Priyanshi 🌸",TITLE="Priyanshi's AI Class 🎓 (in a chat)",
   STATUS="online · Shivank is nerding out",
   joke="But explain it properly, no jargon 🙈",
   JAVA="<br>I will use some Java and backend examples because that is what I know. If any bit sounds like Greek, just ask me. 😄",
   R5CHIP="ROUND 5: THE BACKEND (BEHIND THE SCENES)",
   R5Q="Okay, so what happens behind the scenes when I hit send?",
   R5A="A typical design (I don't know their exact internals) looks like a simple pipeline, like a relay race:",
   BYE="Next chai is on me ☕😄"),
}
for k,p in people.items():
    html=t.replace("{OPENER}",opener(p["n"],p["joke"]))
    for key in ("JAVA","R5CHIP","R5Q","R5A","BYE","TITLE","STATUS"):
        html=html.replace("{"+key+"}",p[key])
    html=html.replace("{WHO}",p["WHO"])
    assert "{" not in html.split("<script>")[0].replace("{--","").split("<style>")[0]
    os.makedirs(k,exist_ok=True)
    open(f"{k}/index.html","w").write(html)
open("index.html","w").write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=vatika/"><title>AI explained</title><a href="vatika/">Open</a>')
print("built")
