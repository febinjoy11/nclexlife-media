# Post captions for the Jan 6-19, 2027 open-loops reels (one set per network), from content_jan.E.
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_jan import E

DISC = "Original practice content, not an actual NCLEX item. For exam prep only, not clinical advice. Narrated with an AI voice."
TIMES = {'A': [('instagram', '10:00'), ('facebook', '12:00'), ('youtube', '16:00'), ('tiktok', '18:00')],
         'B': [('instagram', '19:30'), ('tiktok', '21:00')]}

def short(e): return e['meta']['title'].replace(' #NCLEX', '')

def caps(e):
    t = short(e); tk = e['meta']['takeaway']; tag = e['meta']['tags'][0]
    return {
        'instagram': dict(text=f"{t} 📌\n\n{tk}\n\nSend this to your study buddy. Free NCLEX practice questions at nclex.life, link in bio.\n\n{DISC}\n\n#NCLEX #NCLEXRN #NursingStudents #{tag} #NCLEXPrep",
                          first_comment="Did you get the quiz right? Comment your answer 👇"),
        'facebook': dict(title=t, text=f"{t}\n\n{tk}\n\nSend this to your study buddy. Free NCLEX practice questions at nclex.life.\n\n{DISC}"),
        'youtube': dict(title=e['meta']['title'][:95], text=f"{tk}\n\nFollow for one NCLEX trick a day. Free NCLEX practice questions: nclex.life\n\n{DISC}\n\n#NCLEX #NCLEXRN #NursingStudents #Shorts",
                        tags=['NCLEX', 'NCLEX RN', 'nursing student', 'NCLEX tips', tag.lower()]),
        'tiktok': dict(title=t[:90], text=f"{t}: would you get this one right? Send it to your study buddy 📌 #NCLEX #NCLEXRN #NursingStudent #NurseTok #{tag.lower()}"),
    }

if __name__ == '__main__':
    out = sys.argv[1]
    rows = []
    md = ["# NCLEX Life reels, Jan 6 to 19, 2027: post captions", "",
          "Every reel gets the same caption pattern. Slot A posts to Instagram 10 AM, Facebook 12 PM, YouTube 4 PM and TikTok 6 PM. Slot B posts to Instagram 7:30 PM and TikTok 9 PM (Eastern).", ""]
    for e in E:
        c = caps(e); nets = [n for n, _ in TIMES[e['slot']]]
        md.append(f"## {e['date']} slot {e['slot']}: {short(e)}")
        md.append(f"**Instagram caption:**\n\n{c['instagram']['text']}\n\n**Instagram first comment:** {c['instagram']['first_comment']}\n")
        if 'facebook' in nets: md.append(f"**Facebook:** same body as Instagram, ending \"Free NCLEX practice questions at nclex.life.\" (no hashtags)\n")
        if 'youtube' in nets: md.append(f"**YouTube title:** {c['youtube']['title']}\n")
        md.append(f"**TikTok caption:** {c['tiktok']['text']}\n")
        rows.append(dict(id=e['id'], date=e['date'], slot=e['slot'], caps=c))
    open(f'{out}/captions.md', 'w').write('\n'.join(md))
    json.dump(rows, open(f'{out}/captions.json', 'w'), indent=1, ensure_ascii=False)
    print(len(rows))
