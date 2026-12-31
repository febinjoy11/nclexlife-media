# Jan 6 - Jan 19, 2027: 2 "open loops" reels a day (engine v10, loopengine.py).
# A = main (IG 10:00, FB 12:00, YT 16:00, TikTok 18:00 ET). B = second (IG 19:30, TikTok 21:00 ET).
# Each reel: stakes hook on frame 0, student/nurse dialogue where each answer opens the next question,
# a "pause, pick one" quiz with countdown, the search phrase said out loud, and a send-to-a-friend ending.
import json, os, sys

def B(*pairs, sub=None):
    d = dict(k='big', t=[list(p) for p in pairs])
    if sub: d['sub'] = sub
    return d
def Q(q, opts, ans): return dict(k='quiz', q=q, opts=opts, ans=ans)
def RV(why): return dict(k='reveal', why=why)
def ROW(title, label, value='', c='cyan'): return dict(k='row', title=title, label=label, value=value, c=c)
def VS(left, right, side, text): return dict(k='vs', left=list(left), right=list(right), side=side, text=text)
ENDS = [
    ("Send this to your study buddy. One NCLEX trick a day at nclex dot life.", dict(k='end', t='SEND THIS', sub='to your study buddy', sub2='one NCLEX trick a day')),
    ("Send this to someone testing soon. More free questions at nclex dot life.", dict(k='end', t='SEND THIS', sub='to someone testing soon', sub2='free questions at nclex.life')),
    ("Tag the friend who'd miss this. Free practice at nclex dot life.", dict(k='end', t='TAG A FRIEND', sub="who'd miss this", sub2='free practice at nclex.life')),
]
def N(say, vis): return dict(spk='N', say=say, vis=vis)
def S(say, vis): return dict(spk='S', say=say, vis=vis)

E = []
PALS = ['purple', 'teal', 'navy', 'plum']
def add(date, slot, slug, chip, lines, keys, title, takeaway, tags, end=0):
    say, vis = ENDS[end]
    lines = lines + [N(say, vis)]
    E.append(dict(id=f'{date}-{slot}-{slug}', date=date, slot=slot, palette=PALS[len(E) % 4], chip=chip,
                  keys=keys, lines=lines, meta=dict(title=title, takeaway=takeaway, tags=tags)))

# ---------------- Jan 6 ----------------
add('2027-01-06', 'A', 'five-rights-delegation', 'NCLEX DELEGATION', [
    N("You delegated a normal task. And it's still the wrong call.", B(('NORMAL TASK', 'white'), ('WRONG CALL', 'red'))),
    S("How can taking vital signs be wrong?", B(('VITAL SIGNS', 'cyan'), ('WRONG?', 'yellow'))),
    N("Because NCLEX delegation has five rights, and the task is only one of them.", B(('5 RIGHTS', 'yellow'), sub='of NCLEX delegation')),
    N("Right task.", ROW('5 RIGHTS', 'Right task', c='green')),
    N("Right circumstance.", ROW('5 RIGHTS', 'Right circumstance', c='orange')),
    N("Right person.", ROW('5 RIGHTS', 'Right person', c='cyan')),
    N("Right directions and communication.", ROW('5 RIGHTS', 'Right directions', c='pink')),
    N("And right supervision and evaluation.", ROW('5 RIGHTS', 'Right supervision', c='yellow')),
    N("Now pause. Which right is broken here?", Q("The RN asks the UAP to take vital signs on a client who just became unstable.", ['Right task', 'Right circumstance', 'Right person', 'Right supervision'], 1)),
    N("Right circumstance. Vital signs are fine to delegate, but not on an unstable client.", RV('Unstable client = RN keeps it')),
    S("So unstable always stays with the RN?", B(('UNSTABLE?', 'red'), ('RN KEEPS IT', 'green'))),
    N("Yes. Stable and predictable can be delegated. Unstable stays with you.", VS(('DELEGATE', 'green'), ('RN KEEPS', 'red'), 'L', 'Stable, predictable')),
    N("Unstable, new or unpredictable, you keep.", VS(('DELEGATE', 'green'), ('RN KEEPS', 'red'), 'R', 'Unstable, unpredictable')),
], ['delegation', 'circumstance', 'unstable', 'stable', 'rights', 'right'], 'The 5 Rights of Delegation #NCLEX',
   'The 5 rights of delegation: right task, right circumstance, right person, right directions and communication, right supervision and evaluation. A delegable task on an unstable client breaks "right circumstance."',
   ['Delegation', 'NCLEXPrep'], end=0)
add('2027-01-06', 'B', 'beta-blocker-vs-ccb', 'NCLEX PHARM', [
    N("Her heart rate is 52. Do you still give the metoprolol?", B(('HEART RATE 52', 'red'), ('GIVE IT?', 'yellow'))),
    S("The blood pressure is fine though. 118 over 76.", B(('BP 118/76', 'green'), sub="the student's argument")),
    N("Pause. What does the nurse do?", Q("Metoprolol is due. Apical pulse 52, BP 118/76. Best action?", ['Give it, recheck later', 'Hold it, notify provider', 'Give half the dose', 'Give it with food'], 1)),
    N("Hold it and notify the provider. A typical hold point is a pulse under 60, unless the order says otherwise.", RV('Pulse under 60 = hold, notify')),
    S("Okay, but what about calcium channel blockers? Same rule?", B(('CALCIUM CHANNEL', 'cyan'), ('BLOCKERS?', 'orange'))),
    N("NCLEX beta blocker versus calcium channel blocker. Here's the split.", VS(('BETA BLOCKER', 'pink'), ('CCB', 'cyan'), 'L', "Ends in -lol")),
    N("Beta blockers: count the apical pulse for a full minute first.", VS(('BETA BLOCKER', 'pink'), ('CCB', 'cyan'), 'L', 'Apical pulse, 1 full minute')),
    N("They can also hide the warning signs of low blood sugar.", VS(('BETA BLOCKER', 'pink'), ('CCB', 'cyan'), 'L', 'Can hide low sugar signs')),
    N("Diltiazem and verapamil slow the heart too, so check pulse and blood pressure.", VS(('BETA BLOCKER', 'pink'), ('CCB', 'cyan'), 'R', 'Diltiazem, verapamil: check pulse + BP')),
    N("And no grapefruit juice with them.", VS(('BETA BLOCKER', 'pink'), ('CCB', 'cyan'), 'R', 'No grapefruit juice')),
], ['metoprolol', 'hold', '52', 'grapefruit', 'pulse', 'apical'], 'Beta Blocker vs Calcium Channel Blocker: When to Hold #NCLEX',
   'Metoprolol with an apical pulse of 52: hold and notify the provider (typical hold point under 60 unless the order says otherwise). Beta blockers can hide low blood sugar signs. Diltiazem and verapamil also slow the heart; avoid grapefruit juice.',
   ['Pharmacology', 'NCLEXPrep'], end=1)

# ---------------- Jan 7 ----------------
add('2027-01-07', 'A', 'vancomycin-infusion-reaction', 'NCLEX PHARM', [
    N("Fifteen minutes into vancomycin, his face and neck turn bright red.", B(('BRIGHT RED', 'red'), ('ON VANCOMYCIN', 'white'))),
    S("That's an allergy, right? Call a code?", B(('ALLERGY?', 'orange'), ('CALL A CODE?', 'yellow'))),
    N("Not always. His airway is clear and he's talking. So pause.", Q("Flushed face, neck and chest, itching, airway clear. 15 min into vancomycin. Likely cause?", ['True allergy', 'Infusing too fast', 'Kidney damage', 'Low trough level'], 1)),
    N("Infusing too fast. This is the vancomycin infusion reaction, once called red man syndrome.", RV('Too fast = infusion reaction')),
    S("So what do I do? Just keep going?", B(('KEEP', 'white'), ('GOING?', 'orange'))),
    N("No. Stop the infusion.", ROW('INFUSION REACTION', 'Stop the infusion', c='red')),
    N("Notify the provider. An antihistamine may be ordered.", ROW('INFUSION REACTION', 'Notify, antihistamine', c='orange')),
    N("It's usually restarted at a slower rate, often over two hours, as ordered.", ROW('INFUSION REACTION', 'Restart slower', '~2 h', c='green')),
    S("Then how do I know when it IS anaphylaxis?", B(('WHEN IS IT', 'white'), ('ANAPHYLAXIS?', 'red'))),
    N("Wheezing, throat swelling, or crashing blood pressure. That's anaphylaxis. Stop it and give epinephrine.", VS(('INFUSION RXN', 'orange'), ('ANAPHYLAXIS', 'red'), 'R', 'Wheeze, throat swelling, BP crash')),
], ['vancomycin', 'fast', 'slower', 'epinephrine', 'anaphylaxis', 'stop'], 'Vancomycin: Infusion Reaction vs Anaphylaxis #NCLEX',
   'Flushing of the face, neck and chest with itching during vancomycin usually means it was infused too fast (vancomycin infusion reaction, formerly "red man syndrome"): stop, notify, antihistamine as ordered, restart at a slower rate as ordered (often over 2 hours). Wheezing, throat swelling or a BP crash = anaphylaxis.',
   ['Pharmacology', 'NCLEXPrep'], end=0)
add('2027-01-07', 'B', 'tpa-hold', 'NCLEX NEURO', [
    N("The tPA is ready. One finding means you stop and call.", B(('tPA READY', 'white'), ('ONE FINDING', 'red'), sub='means you stop')),
    S("Isn't faster always better in a stroke?", B(('FASTER', 'yellow'), ('ALWAYS BETTER?', 'white'))),
    N("Faster, yes. But tPA dissolves clots, so a bleed makes it dangerous. Pause.", Q("Suspected stroke. Which finding means HOLD the tPA and call the provider?", ['BP 160/90', 'Last known well 2 h ago', 'CT shows a brain bleed', 'Age 70'], 2)),
    N("A brain bleed on CT. That's why CT comes before tPA.", RV('Bleed on CT = no tPA')),
    S("What else stops it?", B(('WHAT ELSE', 'white'), ('STOPS IT?', 'orange'))),
    N("NCLEX tPA red flags. Blood pressure above 185 over 110 that won't come down.", ROW('HOLD tPA IF', 'BP stays above', '185/110', c='red')),
    N("Head injury or stroke in the last three months.", ROW('HOLD tPA IF', 'Head injury, stroke', '3 months', c='orange')),
    N("Active internal bleeding.", ROW('HOLD tPA IF', 'Active bleeding', c='pink')),
    N("And too much time. Usually more than four and a half hours since last known well.", ROW('HOLD tPA IF', 'Last known well', '4.5+ h', c='yellow')),
], ['tpa', 'bleed', 'ct', '185/110', 'bleeding', 'stroke'], 'tPA for Stroke: When to Hold It #NCLEX',
   'Before tPA (alteplase) for stroke: a CT rules out bleeding. Hold and call for a brain bleed on CT, BP that stays above 185/110, head injury or stroke in the last 3 months, active internal bleeding, or usually more than 4.5 hours since last known well.',
   ['Neuro', 'NCLEXPrep'], end=2)

# ---------------- Jan 8 ----------------
add('2027-01-08', 'A', 'pulmonary-edema-first', 'NCLEX MED-SURG', [
    N("Pink, frothy sputum. You have seconds to make the right move.", B(('PINK FROTHY', 'pink'), ('SPUTUM', 'white'))),
    S("Pink and frothy? What is that?", B(('WHAT IS', 'white'), ('THAT?', 'yellow'))),
    N("Fluid flooding the lungs. Acute pulmonary edema. So pause.", Q("Pink frothy sputum, crackles, SpO2 86%. FIRST action?", ['Give IV furosemide', 'Sit the client upright', 'Insert a urinary catheter', 'Draw blood cultures'], 1)),
    N("Sit them upright. High Fowler's, legs down if possible.", RV("High Fowler's, legs down")),
    S("Why not the diuretic first? That pulls the fluid.", B(('WHY NOT', 'white'), ('LASIX FIRST?', 'cyan'))),
    N("Positioning is instant and needs no order. The diuretic takes time.", B(('INSTANT', 'green'), sub='no order needed')),
    N("NCLEX pulmonary edema. One, sit upright.", ROW('FIRST 3 MOVES', 'Sit upright', c='green')),
    N("Two, give oxygen.", ROW('FIRST 3 MOVES', 'Oxygen', c='cyan')),
    N("Three, the IV diuretic as ordered, then watch output and potassium.", ROW('FIRST 3 MOVES', 'IV diuretic, as ordered', c='orange')),
], ['upright', 'oxygen', 'diuretic', 'frothy', 'pulmonary', 'edema'], 'Pulmonary Edema: First 3 Actions #NCLEX',
   'Pink frothy sputum, crackles and low SpO2 suggest acute pulmonary edema. First: sit the client upright (high Fowler\'s), give oxygen, then the IV diuretic as ordered and monitor output and potassium.',
   ['MedSurg', 'NCLEXPrep'], end=1)
add('2027-01-08', 'B', 'small-vs-large-bowel-obstruction', 'NCLEX MED-SURG', [
    N("Two bowel obstructions. One makes you vomit early. One makes you swell.", B(('VOMIT EARLY', 'orange'), ('OR SWELL?', 'cyan'))),
    S("Wait, does it matter which one?", B(('DOES IT', 'white'), ('MATTER?', 'yellow'))),
    N("It's a classic NCLEX bowel obstruction question. Pause.", Q("Which finding points to a LARGE bowel obstruction?", ['Early, frequent vomiting', 'Marked abdominal distension', 'Sudden upper belly cramps', 'Pain relieved by eating'], 1)),
    N("Marked distension. The large bowel has a lot of room to fill.", RV('Large bowel = big distension')),
    S("So small bowel is the vomiting one?", B(('SMALL BOWEL', 'orange'), ('= VOMITING?', 'white'))),
    N("Yes. Small bowel: early, heavy vomiting.", VS(('SMALL', 'orange'), ('LARGE', 'cyan'), 'L', 'Early, heavy vomiting')),
    N("Sudden, cramping pain.", VS(('SMALL', 'orange'), ('LARGE', 'cyan'), 'L', 'Sudden cramping')),
    N("Large bowel: slow onset, constipation, big distension. Vomiting comes late.", VS(('SMALL', 'orange'), ('LARGE', 'cyan'), 'R', 'Slow, constipated, distended')),
    S("And what does the nurse do for both?", B(('FOR BOTH?', 'white'))),
    N("Nothing by mouth, and an NG tube to decompress, as ordered.", B(('NPO', 'yellow'), ('+ NG TUBE', 'green'))),
], ['large', 'small', 'distension', 'vomiting', 'npo', 'ng'], 'Small vs Large Bowel Obstruction #NCLEX',
   'Small bowel obstruction: early, heavy vomiting and sudden cramping. Large bowel obstruction: slower onset, constipation and marked distension, with late vomiting. Both: NPO and NG tube decompression as ordered.',
   ['MedSurg', 'NCLEXPrep'], end=0)

# ---------------- Jan 9 ----------------
add('2027-01-09', 'A', 'tet-spell', 'NCLEX PEDS', [
    N("A toddler turns blue while crying. One position can fix it.", B(('TURNING BLUE', 'cyan'), ('WHILE CRYING', 'white'))),
    S("Blue? Shouldn't we lay him flat?", B(('LAY HIM', 'white'), ('FLAT?', 'orange'))),
    N("He has tetralogy of Fallot. This is a tet spell. Pause.", Q("Toddler with tetralogy of Fallot turns blue and breathless while crying. FIRST?", ['Lay flat, legs straight', 'Knee-to-chest position', "High Fowler's position", 'Encourage more crying'], 1)),
    N("Knee-to-chest. It pushes more blood to the lungs.", RV('Knee-to-chest')),
    S("Why does bending the knees help the lungs?", B(('KNEES', 'yellow'), ('→ LUNGS?', 'cyan'))),
    N("It raises resistance in the body's vessels, so less blood bypasses the lungs.", B(('MORE BLOOD', 'green'), ('TO LUNGS', 'cyan'))),
    S("Is that why older kids squat?", B(('WHY KIDS', 'white'), ('SQUAT', 'orange'))),
    N("Exactly. NCLEX tet spell: knee-to-chest, keep the child calm, give oxygen as ordered.", ROW('TET SPELL', 'Knee-to-chest, calm, O2', c='green')),
    N("And call the provider. Morphine may be ordered.", ROW('TET SPELL', 'Call the provider', c='cyan')),
], ['knee-to-chest', 'tet', 'fallot', 'blue', 'squat', 'lungs'], 'Tet Spell: Knee-to-Chest #NCLEX',
   'Tet spell (tetralogy of Fallot): place the child knee-to-chest to raise systemic resistance and push more blood to the lungs, keep the child calm, give oxygen and call the provider; morphine may be ordered. Older children squat for the same reason.',
   ['PedsNursing', 'NCLEXPrep'], end=2)
add('2027-01-09', 'B', 'newborn-vital-signs', 'NCLEX PEDS', [
    N("This newborn's numbers look scary. Only one is actually a problem.", B(('ONLY ONE', 'red'), ('IS A PROBLEM', 'white'))),
    S("A heart rate of 150 sounds way too fast.", B(('HR 150?', 'orange'), sub='too fast?')),
    N("For a newborn, that's normal. NCLEX newborn vital signs.", ROW('NEWBORN NORMALS', 'Heart rate', '110–160', c='pink')),
    N("Breathing, 30 to 60 a minute.", ROW('NEWBORN NORMALS', 'Respirations', '30–60', c='cyan')),
    N("Temperature, 36.5 to 37.5 Celsius.", ROW('NEWBORN NORMALS', 'Temperature', '36.5–37.5 °C', c='green')),
    N("Now pause. Which one do you report?", Q("Which newborn finding should the nurse report?", ['Heart rate 150', 'Respirations 72', 'Temp 36.8 °C', '5-second breathing pauses'], 1)),
    N("Respirations of 72. Over 60 is too fast.", RV('Over 60 breaths = report')),
    S("But the breathing pauses sound worse!", B(('BREATHING', 'white'), ('PAUSES?', 'orange'))),
    N("Short pauses are normal periodic breathing. A pause of 20 seconds or more, or any pause with color change or a slow heart rate, is apnea. Report that.", B(('20+ SECONDS', 'red'), sub='or blue / slow HR = apnea, report')),
], ['150', '72', 'newborn', 'apnea', 'periodic', '60'], 'Newborn Vital Signs: Normal or Not? #NCLEX',
   'Newborn normals: heart rate 110-160, respirations 30-60, temperature 36.5-37.5 °C. Respirations over 60 are tachypnea; report. Short pauses are normal periodic breathing, but a pause of 20 seconds or more, or any pause with color change or a slow heart rate, is apnea. Ranges vary slightly by source.',
   ['PedsNursing', 'NCLEXPrep'], end=1)

# ---------------- Jan 10 ----------------
add('2027-01-10', 'A', 'mania-finger-foods', 'NCLEX MENTAL HEALTH', [
    N("She hasn't eaten in two days. And she won't sit down for a meal.", B(('2 DAYS', 'red'), ('NO FOOD', 'white'))),
    S("So we make her sit until she eats?", B(('MAKE HER', 'white'), ('SIT?', 'orange'))),
    N("That's the trap in this NCLEX mania question. Pause.", Q("A client in acute mania paces and won't sit for meals. Best option?", ['Insist on 30 min at table', 'Offer sandwiches to carry', 'Skip meals until calm', 'Eat in the busy dining room'], 1)),
    N("Finger foods she can eat on the move.", RV('Finger foods on the go')),
    S("What kind of finger foods?", B(('WHAT', 'white'), ('KIND?', 'yellow'))),
    N("High calorie, high protein. Sandwiches, cheese, fruit, and plenty of fluids.", ROW('MANIA CARE', 'High-calorie finger foods', c='green')),
    N("Keep the room quiet and low stimulation.", ROW('MANIA CARE', 'Quiet, low stimulation', c='cyan')),
    N("Set calm, firm, consistent limits.", ROW('MANIA CARE', 'Firm, consistent limits', c='orange')),
    S("And no group games?", B(('GROUP', 'white'), ('GAMES?', 'orange'))),
    N("Skip competitive games. Pick solo activities like walking or drawing.", B(('SOLO', 'green'), ('NOT COMPETITIVE', 'white'))),
], ['finger', 'foods', 'mania', 'calorie', 'protein', 'quiet'], 'Mania: Finger Foods and Safety #NCLEX',
   'Acute mania: offer high-calorie, high-protein finger foods and fluids she can eat on the move, keep the environment quiet and low-stimulation, set calm firm limits, and choose solo, non-competitive activities.',
   ['PsychNursing', 'NCLEXPrep'], end=0)
add('2027-01-10', 'B', 'suicide-sudden-calm', 'NCLEX MENTAL HEALTH', [
    N("He's suddenly calm and smiling. And that's exactly what worries you.", B(('SUDDENLY', 'white'), ('CALM', 'cyan'), sub='why that worries a nurse')),
    S("Isn't calm a good sign? He's getting better.", B(('GETTING', 'white'), ('BETTER?', 'green'))),
    N("Not always. Pause. Which statement needs follow-up right now?", Q("A client with depression says... Which needs IMMEDIATE follow-up?", ["I'm sleeping better", "I won't need my guitar now", "I'm nervous about discharge", 'I miss my dog'], 1)),
    N("Saying he won't need his things. Giving belongings away is a red flag.", RV('Giving away belongings = red flag')),
    S("So what do I say? Won't asking put the idea in his head?", B(('WILL ASKING', 'white'), ('MAKE IT WORSE?', 'orange'))),
    N("No. Asking directly does not plant the idea. NCLEX suicide risk: ask clearly.", B(('ASK', 'yellow'), ('DIRECTLY', 'white'))),
    N("Then stay with him, keep him safe, and report it right away.", ROW('NEXT STEPS', 'Stay, keep safe, report', c='cyan')),
    N("Watch closely as depression starts to lift, because energy comes back before mood.", ROW('NEXT STEPS', 'Watch as mood lifts', c='yellow')),
], ['calm', 'directly', 'away', 'ask', 'safe', 'report'], 'Suicide Risk: The Sudden-Calm Red Flag #NCLEX',
   'A sudden calm, giving belongings away or saying "I won\'t need it" can signal suicide risk. Ask directly (asking does not plant the idea), stay with the client, keep them safe and report right away. Risk can rise as energy returns early in treatment. If you are struggling yourself, call or text 988 (US and Canada).',
   ['PsychNursing', 'NCLEXPrep'], end=1)

# ---------------- Jan 11 ----------------
add('2027-01-11', 'A', 'c-diff-soap', 'NCLEX INFECTION', [
    N("You cleaned your hands perfectly. And you still carried C diff out of the room.", B(('CLEAN HANDS', 'green'), ('STILL C. DIFF', 'red'))),
    S("How? I used the hand sanitizer.", B(('HAND', 'white'), ('SANITIZER?', 'cyan'))),
    N("That's the problem. Pause.", Q("Leaving the room of a client with C. diff. Clean your hands with?", ['Alcohol hand rub', 'Soap and water', 'Gloves only, no washing', 'Sanitizer twice'], 1)),
    N("Soap and water. Alcohol doesn't kill C diff spores.", RV('Spores: soap + water')),
    S("So the soap kills them?", B(('SOAP', 'white'), ('KILLS THEM?', 'yellow'))),
    N("Mostly the rubbing and rinsing wash them off. NCLEX C diff, three rules.", ROW('C. DIFF RULES', 'Soap and water', c='green')),
    N("Contact precautions, with gown and gloves.", ROW('C. DIFF RULES', 'Gown and gloves', c='cyan')),
    N("And clean the room with a bleach-based product.", ROW('C. DIFF RULES', 'Bleach-based cleaner', c='orange')),
    S("And the stethoscope?", B(('MY', 'white'), ('STETHOSCOPE?', 'orange'))),
    N("Keep dedicated equipment in that room.", B(('DEDICATED', 'yellow'), ('EQUIPMENT', 'white'))),
], ['spores', 'soap', 'bleach', 'gown', 'gloves', 'alcohol'], 'C. diff: Soap, Not Sanitizer #NCLEX',
   'C. difficile spores are not killed by alcohol hand rub: wash with soap and water. Use contact precautions (gown and gloves), clean with a bleach-based (sporicidal) product, and keep dedicated equipment in the room.',
   ['InfectionControl', 'NCLEXPrep'], end=2)
add('2027-01-11', 'B', 'steroids-never-stop', 'NCLEX PHARM', [
    N("He feels great. So he plans to stop his prednisone tomorrow.", B(('STOPPING', 'white'), ('PREDNISONE', 'orange'), sub='tomorrow?')),
    S("If he feels fine, why not?", B(('WHY', 'white'), ('NOT?', 'yellow'))),
    N("Pause. What's the danger?", Q("A client on prednisone for months wants to stop it suddenly. Main danger?", ['Rebound acne', 'Adrenal crisis', 'High blood sugar', 'Weight gain'], 1)),
    N("Adrenal crisis. His body stopped making its own steroid. Taper it, never stop suddenly.", RV('Never stop suddenly: taper')),
    S("Okay. What else do steroids do?", B(('WHAT ELSE?', 'white'))),
    N("NCLEX steroid side effects. High blood sugar.", ROW('STEROID EFFECTS', 'High blood sugar', c='orange')),
    N("Higher infection risk.", ROW('STEROID EFFECTS', 'Infection risk', c='red')),
    N("Fluid retention and weight gain.", ROW('STEROID EFFECTS', 'Fluid, weight gain', c='cyan')),
    N("Mood changes and trouble sleeping.", ROW('STEROID EFFECTS', 'Mood, insomnia', c='pink')),
    N("And bone loss.", ROW('STEROID EFFECTS', 'Bone loss', c='yellow')),
    S("Any tip for taking it?", B(('TIP?', 'yellow'))),
    N("Take it with food, usually in the morning.", B(('WITH FOOD', 'green'), ('IN THE MORNING', 'white'))),
], ['prednisone', 'adrenal', 'taper', 'suddenly', 'infection', 'sugar'], 'Steroids: 5 Side Effects, Never Stop Suddenly #NCLEX',
   'Long-term prednisone: never stop suddenly (risk of adrenal crisis); taper as ordered. Side effects: high blood sugar, infection risk, fluid retention and weight gain, mood changes and insomnia, bone loss. Take with food, usually in the morning.',
   ['Pharmacology', 'NCLEXPrep'], end=0)

# ---------------- Jan 12 ----------------
add('2027-01-12', 'A', 'abcs-vs-maslow', 'NCLEX PRIORITY', [
    N("Four clients call at once. Pick wrong, and someone can't breathe.", B(('4 CLIENTS', 'white'), ('WHO FIRST?', 'red'))),
    S("I always go to whoever is in the most pain.", B(('MOST', 'white'), ('PAIN?', 'orange'))),
    N("Pain matters, but it's not first. Pause.", Q('Who does the nurse see FIRST?', ['Anxious client before surgery', 'Client with new stridor', 'Pain 6 out of 10', 'Client asking about discharge'], 1)),
    N("New stridor. That's the airway.", RV('Airway first')),
    S("Then why do people talk about Maslow?", B(('WHY', 'white'), ('MASLOW?', 'cyan'))),
    N("NCLEX priority uses Maslow's order. Physical needs beat safety, and safety beats feelings.", ROW('MASLOW ORDER', 'Physical needs', '1st', c='red')),
    N("Safety next.", ROW('MASLOW ORDER', 'Safety', '2nd', c='orange')),
    N("Then love and belonging, then esteem.", ROW('MASLOW ORDER', 'Love, then esteem', '3rd, 4th', c='cyan')),
    S("And A B C?", B(('AND', 'white'), ('A B C?', 'yellow'))),
    N("A B C ranks the physical needs. Airway, then breathing, then circulation.", B(('AIRWAY', 'red'), ('BREATHING', 'orange'), ('CIRCULATION', 'pink'))),
], ['airway', 'stridor', 'maslow', 'breathing', 'circulation', 'safety'], 'ABCs vs Maslow: Who Do You See First? #NCLEX',
   'Prioritization: Maslow says physical needs come first, then safety, then love and belonging, then esteem. Within physical needs, ABC: airway, breathing, circulation. New stridor is an airway problem, so that client is first.',
   ['Prioritization', 'NCLEXPrep'], end=1)
add('2027-01-12', 'B', 'anaphylaxis-epi-first', 'NCLEX PHARM', [
    N("Her throat is closing. And students often grab the wrong drug first.", B(('THROAT CLOSING', 'red'), ('WRONG DRUG?', 'yellow'))),
    S("Wait. Isn't that a Benadryl thing?", B(('BENADRYL?', 'cyan'), sub='the common pick')),
    N("That's the trap. For NCLEX anaphylaxis, one drug always comes first.", B(('NCLEX', 'white'), ('ANAPHYLAXIS', 'orange'), sub='one drug comes first')),
    N("So pause. Which one do you give first?", Q('Tight throat, wheezing, BP dropping after a bee sting. Give FIRST?', ['Diphenhydramine IV', 'Epinephrine IM', 'Methylprednisolone IV', 'Albuterol nebulizer'], 1)),
    N("Epinephrine. Into the outer thigh muscle.", RV('Epinephrine IM, outer thigh')),
    S("But why not the antihistamine?", B(('WHY NOT', 'white'), ('BENADRYL?', 'cyan'))),
    N("Benadryl only helps the hives and itching.", VS(('BENADRYL', 'cyan'), ('EPI', 'green'), 'L', 'Hives, itching')),
    N("Epi opens the airway and raises the blood pressure.", VS(('BENADRYL', 'cyan'), ('EPI', 'green'), 'R', 'Opens airway, raises BP')),
    S("Okay. What comes next?", B(('WHAT COMES', 'white'), ('NEXT?', 'orange'))),
    N("Call for help right away. If she's not better, repeat the epi in 5 to 15 minutes.", ROW('NEXT STEPS', 'Help + repeat epi', '5–15 min', c='green')),
    N("Lay her flat with legs raised, or let her sit up if breathing is hard.", ROW('NEXT STEPS', 'Legs up (sit up if breathless)', c='cyan')),
    N("And give oxygen and IV fluids.", ROW('NEXT STEPS', 'Oxygen, IV fluids', c='orange')),
], ['epinephrine', 'epi', 'airway', 'benadryl', 'anaphylaxis'], 'Anaphylaxis: Epinephrine Before Everything #NCLEX',
   'Anaphylaxis (tight throat, wheezing, falling BP): epinephrine IM in the outer thigh comes first. Antihistamines only help hives and itching. Call for help right away; if no improvement, repeat epinephrine in 5-15 minutes. Lie flat with legs raised (or sit up if breathing is hard), give oxygen and IV fluids.',
   ['Pharmacology', 'NCLEXPrep'], end=2)

# ---------------- Jan 13 ----------------
add('2027-01-13', 'A', 'cant-delegate-uap', 'NCLEX DELEGATION', [
    N("Your UAP offers to help. Three of these four tasks will get your license in trouble.", B(('3 OF 4', 'red'), ('ARE A TRAP', 'white'))),
    S("They're all simple though. Why not?", B(('ALL', 'white'), ('SIMPLE?', 'cyan'))),
    N("Because some need nursing judgment. Pause.", Q('Which task can the RN give to the UAP?', ['Teach inhaler use', 'Assess a new admission', 'Measure intake and output', 'Evaluate pain after morphine'], 2)),
    N("Measuring intake and output. It's routine and needs no judgment.", RV('Routine, no judgment = UAP')),
    S("So what can I never hand off?", B(('NEVER', 'red'), ('HAND OFF?', 'white'))),
    N("NCLEX delegation: four things stay with the RN. Assessment.", ROW('RN KEEPS', 'Assessment', c='red')),
    N("Teaching.", ROW('RN KEEPS', 'Teaching', c='orange')),
    N("Evaluation.", ROW('RN KEEPS', 'Evaluation', c='pink')),
    N("And care of unstable clients.", ROW('RN KEEPS', 'Unstable clients', c='yellow')),
    S("Is there an easy way to remember?", B(('EASY', 'white'), ('WAY?', 'yellow'))),
    N("If it needs your judgment, it stays with you.", B(('NEEDS JUDGMENT?', 'white'), ('RN KEEPS IT', 'green'))),
], ['intake', 'output', 'assessment', 'teaching', 'evaluation', 'unstable', 'judgment'], "4 Things You Can't Delegate to a UAP #NCLEX",
   'The RN keeps assessment, teaching, evaluation and the care of unstable clients. Routine tasks with no judgment, like measuring intake and output, can go to the UAP.',
   ['Delegation', 'NCLEXPrep'], end=0)
add('2027-01-13', 'B', 'metformin-contrast', 'NCLEX PHARM', [
    N("A routine CT scan. And one pill on his list turns risky with the contrast.", B(('ROUTINE CT', 'white'), ('ONE PILL', 'red'), sub='risky with contrast')),
    S("Which one? He's only on metformin.", B(('ONLY', 'white'), ('METFORMIN?', 'cyan'))),
    N("That's the one. Pause.", Q('A client on metformin is scheduled for a CT with IV contrast. Nurse should?', ['Give an extra dose', 'Hold it, check kidney labs', 'Give it with the contrast', 'Stop it forever'], 1)),
    N("Hold it as ordered and check the kidney labs.", RV('Hold metformin, check kidney labs')),
    S("Why does contrast matter?", B(('WHY', 'white'), ('CONTRAST?', 'orange'))),
    N("Contrast can strain the kidneys. If they slow down, metformin builds up.", B(('CONTRAST', 'cyan'), ('→ KIDNEYS', 'orange'))),
    S("And then what happens?", B(('THEN', 'white'), ('WHAT?', 'yellow'))),
    N("A rare but dangerous problem: lactic acidosis.", B(('LACTIC', 'red'), ('ACIDOSIS', 'red'))),
    N("So NCLEX metformin and contrast: hold it as ordered, often for 48 hours after.", ROW('METFORMIN + CONTRAST', 'Hold as ordered', 'often 48 h', c='orange')),
    N("Then restart once kidney function is rechecked, per your facility's protocol.", ROW('METFORMIN + CONTRAST', 'Restart after kidney labs', c='green')),
], ['metformin', 'contrast', 'kidney', 'lactic', 'acidosis', '48'], 'Metformin: Hold Before Contrast #NCLEX',
   'Metformin and iodinated IV contrast: hold metformin as ordered (especially with reduced kidney function), check kidney labs, and restart once kidney function is rechecked (often after 48 hours), because reduced kidney function lets metformin build up (rare risk of lactic acidosis). Follow facility protocol.',
   ['Pharmacology', 'NCLEXPrep'], end=1)

# ---------------- Jan 14 ----------------
add('2027-01-14', 'A', 'phenytoin', 'NCLEX PHARM', [
    N("His phenytoin level is 26. And his eyes are giving it away.", B(('LEVEL 26', 'red'), ('WATCH THE EYES', 'white'))),
    S("Is 26 even high?", B(('IS 26', 'white'), ('HIGH?', 'yellow'))),
    N("The usual range is 10 to 20. So pause.", Q('Phenytoin level 26 mcg/mL. Which finding fits?', ['Nystagmus, unsteady gait', 'Hair loss', 'Low blood sugar', 'Fine hand tremor'], 0)),
    N("Nystagmus and an unsteady gait. Classic phenytoin toxicity.", RV('Nystagmus + ataxia = toxic')),
    S("What should he watch for long-term?", B(('LONG', 'white'), ('TERM?', 'cyan'))),
    N("NCLEX phenytoin. Gum overgrowth, so brush, floss, and see the dentist.", ROW('PHENYTOIN', 'Gum overgrowth', 'floss + dentist', c='pink')),
    N("A new rash means call the provider right away. It can turn serious.", ROW('PHENYTOIN', 'New rash', 'call provider', c='red')),
    N("And never stop it suddenly, or seizures can come back.", ROW('PHENYTOIN', 'Never stop suddenly', c='orange')),
    S("Anything special for IV?", B(('IV', 'cyan'), ('PHENYTOIN?', 'white'))),
    N("Give it slowly, mixed only with normal saline.", B(('SLOW', 'yellow'), ('SALINE ONLY', 'green'))),
], ['phenytoin', 'nystagmus', '26', 'gum', 'rash', 'saline'], 'Phenytoin: Gums, Levels, Rash #NCLEX',
   'Phenytoin: usual therapeutic range 10-20 mcg/mL. Toxicity: nystagmus, unsteady gait, slurred speech. Gum overgrowth (brush, floss, dentist), a new rash means call the provider right away, never stop suddenly. IV: give slowly, mixed only with normal saline.',
   ['Pharmacology', 'NCLEXPrep'], end=2)
add('2027-01-14', 'B', 'iv-potassium-never', 'NCLEX PHARM', [
    N("One potassium order on this screen could stop a heart. Can you spot it?", B(('ONE ORDER', 'white'), ('STOPS A HEART', 'red'))),
    S("They're all potassium. What's the difference?", B(('ALL', 'white'), ('POTASSIUM?', 'cyan'))),
    N("How it's given. Pause.", Q('Which potassium order should the nurse question?', ['KCl 40 mEq by mouth', 'KCl 10 mEq IV push', 'KCl 10 mEq IV over 1 hour', 'Recheck K+ in 4 hours'], 1)),
    N("IV push. Never push potassium.", RV('Never IV push')),
    S("Okay. Any other never rules?", B(('OTHER', 'white'), ('NEVER RULES?', 'orange'))),
    N("NCLEX IV potassium. Never push it.", ROW('IV POTASSIUM', 'Never IV push', c='red')),
    N("Never give it undiluted.", ROW('IV POTASSIUM', 'Never undiluted', c='orange')),
    N("Never run it fast. Usually no more than 10 an hour through a peripheral line.", ROW('IV POTASSIUM', 'Max rate, peripheral', '~10 mEq/h', c='pink')),
    N("And never start it without urine output.", ROW('IV POTASSIUM', 'Check urine first', '30+ mL/h', c='yellow')),
    S("Why the urine?", B(('WHY THE', 'white'), ('URINE?', 'yellow'))),
    N("The kidneys clear potassium. No urine, and it builds up fast.", B(('NO URINE', 'red'), ('= BUILDUP', 'white'))),
], ['potassium', 'push', 'undiluted', 'urine', '10', 'never'], 'IV Potassium: 4 Never-Dos #NCLEX',
   'IV potassium: never IV push, never undiluted, never fast (usually no more than 10 mEq/hour through a peripheral line, per protocol), and check urine output first (about 30 mL/hour or more), since the kidneys clear potassium.',
   ['Pharmacology', 'NCLEXPrep'], end=0)

# ---------------- Jan 15 ----------------
add('2027-01-15', 'A', 'trach-dislodged', 'NCLEX MED-SURG', [
    N("His trach just came out. What you grab next decides how this goes.", B(('TRACH', 'white'), ('CAME OUT', 'red'))),
    S("Grab what? I'd just panic.", B(('GRAB', 'white'), ('WHAT?', 'yellow'))),
    N("So prepare before it happens. Pause.", Q('What must always be at the bedside of a client with a tracheostomy?', ['Spare trach and obturator', 'Extra pillow', 'Tongue blade', 'Nasal cannula only'], 0)),
    N("A spare trach and the obturator. Plus suction and a bag-valve mask.", RV('Spare trach + obturator')),
    S("So I just put the new one back in?", B(('PUT IT', 'white'), ('BACK IN?', 'orange'))),
    N("Depends on how new the trach is. NCLEX trach dislodgement.", VS(('OLD TRACT', 'green'), ('NEW TRACT', 'red'), 'L', 'Healed tract')),
    N("If the tract is healed, a trained nurse may reinsert the spare using the obturator.", VS(('OLD TRACT', 'green'), ('NEW TRACT', 'red'), 'L', 'Reinsert spare with obturator')),
    N("If it's new, usually under a week, call for help right away and oxygenate.", VS(('OLD TRACT', 'green'), ('NEW TRACT', 'red'), 'R', 'Call for help, oxygenate')),
    N("A fresh tract can close or misplace the tube.", VS(('OLD TRACT', 'green'), ('NEW TRACT', 'red'), 'R', "Don't force it blindly")),
    S("Either way, I stay with him?", B(('STAY', 'yellow'), ('WITH HIM?', 'white'))),
    N("Always. Stay, call for help, and support his breathing.", B(('STAY', 'green'), ('CALL', 'yellow'), ('OXYGENATE', 'cyan'))),
], ['trach', 'obturator', 'spare', 'tract', 'oxygenate', 'bedside'], 'Trach Dislodged: First Action #NCLEX',
   'Keep a spare trach and obturator (plus suction and a bag-valve mask) at the bedside. If a trach comes out: with a healed tract a trained nurse may reinsert the spare using the obturator; with a new tract (usually under a week) call for help right away and oxygenate. Stay with the client. Follow facility policy.',
   ['MedSurg', 'NCLEXPrep'], end=1)
add('2027-01-15', 'B', 'hip-fracture-signs', 'NCLEX MED-SURG', [
    N("She fell at home. Look at her leg, and you'll know.", B(('SHE FELL', 'white'), ('LOOK AT', 'yellow'), ('THE LEG', 'yellow'))),
    S("Know what? It's just bruised, right?", B(('JUST', 'white'), ('BRUISED?', 'cyan'))),
    N("Pause. Which finding suggests a hip fracture?", Q('An older adult fell. Which finding suggests a hip fracture?', ['Leg longer, turned inward', 'Leg shorter, turned outward', 'Bruised knee only', 'Swollen ankle'], 1)),
    N("Shorter and turned outward. Plus groin or hip pain, and she can't bear weight.", RV('Short + turned OUT')),
    S("Wait, I learned short and turned IN.", B(('TURNED', 'white'), ('IN?', 'orange'))),
    N("That's a different NCLEX picture. Hip fracture versus a dislocated hip replacement.", VS(('FRACTURE', 'orange'), ('DISLOCATED', 'cyan'), 'L', 'Short, turned OUT')),
    N("A posterior dislocation after a hip replacement looks short and turned in.", VS(('FRACTURE', 'orange'), ('DISLOCATED', 'cyan'), 'R', 'Short, turned IN')),
    S("And for the fracture, what's my move?", B(('MY', 'white'), ('MOVE?', 'yellow'))),
    N("Keep her still, check pulses, color and feeling below the injury, and manage pain.", B(('KEEP STILL', 'yellow'), sub='check pulses, color, sensation')),
], ['shorter', 'outward', 'inward', 'fracture', 'dislocation', 'hip'], 'Hip Fracture: Short and Turned Out #NCLEX',
   'Hip fracture after a fall: the leg is shortened and externally rotated (turned out), with groin or hip pain and inability to bear weight. A posterior dislocation after hip replacement looks shortened and internally rotated. Keep still, check neurovascular status, manage pain.',
   ['MedSurg', 'NCLEXPrep'], end=2)

# ---------------- Jan 16 ----------------
add('2027-01-16', 'A', 'oxytocin-stop', 'NCLEX MATERNITY', [
    N("Six contractions in ten minutes, and the baby's heart rate is dipping late.", B(('6 IN 10', 'red'), ('LATE DIPS', 'orange'))),
    S("Labor's moving fast. That's good, right?", B(('FAST', 'white'), ('= GOOD?', 'green'))),
    N("Not on oxytocin. Pause.", Q('Oxytocin running. 6 contractions in 10 minutes and late decelerations. FIRST?', ['Increase the rate', 'Stop the oxytocin', 'Check her temperature', 'Encourage pushing'], 1)),
    N("Stop the oxytocin.", RV('Stop the oxytocin')),
    S("Why are late dips so bad?", B(('WHY ARE', 'white'), ('LATE DIPS BAD?', 'orange'))),
    N("They can mean the baby isn't getting enough oxygen between contractions.", B(('LESS OXYGEN', 'red'), ('FOR BABY', 'white'))),
    N("NCLEX oxytocin. After you stop it, turn her on her side.", ROW('AFTER STOPPING', 'Side-lying', c='cyan')),
    N("Give an IV fluid bolus, as ordered.", ROW('AFTER STOPPING', 'IV fluid bolus', c='green')),
    N("And notify the provider.", ROW('AFTER STOPPING', 'Notify provider', c='orange')),
    S("So what counts as too many?", B(('HOW MANY', 'white'), ('IS TOO MANY?', 'yellow'))),
    N("More than five contractions in ten minutes, averaged over thirty minutes, is too many.", B(('MORE THAN 5', 'red'), ('IN 10 MIN', 'white'), sub='= too many')),
], ['oxytocin', 'stop', 'late', 'side', 'contractions', 'five'], 'Oxytocin: When to Stop the Drip #NCLEX',
   'On oxytocin, more than 5 contractions in 10 minutes averaged over 30 minutes (tachysystole) or late decelerations: stop the oxytocin, turn her on her side, give an IV fluid bolus as ordered and notify the provider. Late decelerations can mean reduced oxygen to the baby.',
   ['Maternity', 'NCLEXPrep'], end=0)
add('2027-01-16', 'B', 'lead-poisoning', 'NCLEX PEDS', [
    N("A cranky toddler with a tummy ache. The real clue is in the walls.", B(('THE CLUE', 'white'), ('IS IN THE WALLS', 'yellow'))),
    S("The walls? What do walls have to do with it?", B(('THE', 'white'), ('WALLS?', 'orange'))),
    N("Old paint. Pause.", Q('Toddler in a 1950s home, eats paint chips, irritable, constipated. Main concern?', ['Iron overdose', 'Lead poisoning', 'Appendicitis', 'Lactose intolerance'], 1)),
    N("Lead poisoning. Older homes can have lead paint and dust.", RV('Old paint = lead risk')),
    S("What signs should I look for?", B(('WHAT', 'white'), ('SIGNS?', 'cyan'))),
    N("NCLEX lead poisoning. Irritability and tiredness.", ROW('LEAD SIGNS', 'Irritable, tired', c='orange')),
    N("Belly pain and constipation.", ROW('LEAD SIGNS', 'Belly pain, constipation', c='pink')),
    N("Eating non-food things, called pica.", ROW('LEAD SIGNS', 'Pica', c='cyan')),
    N("And slowed development or learning.", ROW('LEAD SIGNS', 'Slowed development', c='yellow')),
    S("How do we know for sure?", B(('FOR', 'white'), ('SURE?', 'yellow'))),
    N("A blood lead test. And the home needs to be checked too.", B(('BLOOD TEST', 'green'), ('+ CHECK HOME', 'white'))),
], ['lead', 'paint', 'pica', 'constipation', 'blood', 'irritable'], 'Lead Poisoning: 4 Signs #NCLEX',
   'Lead poisoning in children: irritability and tiredness, belly pain and constipation, pica (eating non-food items) and slowed development. Older homes may have lead paint and dust. Confirm with a blood lead test and check the home.',
   ['PedsNursing', 'NCLEXPrep'], end=1)

# ---------------- Jan 17 ----------------
add('2027-01-17', 'A', 'denial-vs-rationalization', 'NCLEX MENTAL HEALTH', [
    N("Two clients drink too much. Their excuses sound different, and NCLEX wants the name.", B(('SAME DRINKING', 'white'), ('DIFFERENT EXCUSE', 'yellow'))),
    S("An excuse is an excuse, isn't it?", B(('AN EXCUSE', 'white'), ('IS AN EXCUSE?', 'orange'))),
    N("Not on this test. Pause.", Q('"I only drink because my job is so stressful." Which defense mechanism?', ['Denial', 'Rationalization', 'Projection', 'Displacement'], 1)),
    N("Rationalization. A reason that sounds logical, to justify it.", RV('Logical-sounding excuse')),
    S("So what would denial sound like?", B(('WHAT IS', 'white'), ('DENIAL?', 'cyan'))),
    N("NCLEX denial versus rationalization. Denial refuses the problem exists.", VS(('DENIAL', 'cyan'), ('RATIONALIZE', 'orange'), 'L', 'Refuses it exists')),
    N("I don't have a drinking problem, after a second DUI.", VS(('DENIAL', 'cyan'), ('RATIONALIZE', 'orange'), 'L', '"I don\'t have a problem"')),
    N("Rationalization admits it, but explains it away.", VS(('DENIAL', 'cyan'), ('RATIONALIZE', 'orange'), 'R', 'Admits it, explains it away')),
    N("I drink because of my job.", VS(('DENIAL', 'cyan'), ('RATIONALIZE', 'orange'), 'R', '"It\'s because of my job"')),
    S("Any trick to remember?", B(('TRICK?', 'yellow'))),
    N("Denial says no. Rationalization says yes, but.", B(('NO', 'cyan'), ('VS', 'white'), ('YES, BUT', 'orange'))),
], ['denial', 'rationalization', 'excuse', 'logical', 'but'], 'Denial vs Rationalization #NCLEX',
   'Denial refuses that a problem exists ("I don\'t have a drinking problem" after a second DUI). Rationalization admits it but gives a logical-sounding excuse ("I only drink because my job is stressful"). Denial says no; rationalization says yes, but.',
   ['PsychNursing', 'NCLEXPrep'], end=2)
add('2027-01-17', 'B', 'restraint-rules', 'NCLEX SAFETY', [
    N("You tie the restraint to the side rail. Then someone lowers the rail.", B(('TIED TO', 'white'), ('THE SIDE RAIL', 'red'))),
    S("What happens when the rail goes down?", B(('RAIL', 'white'), ('GOES DOWN?', 'orange'))),
    N("It can pull on the client and injure them. Pause.", Q('Where should a soft wrist restraint be secured?', ['To the side rail', 'Bed frame, quick-release knot', 'Under the mattress', 'Tight square knot on the rail'], 1)),
    N("To the bed frame, with a quick-release knot.", RV('Bed frame + quick release')),
    S("What are the other rules?", B(('OTHER', 'white'), ('RULES?', 'cyan'))),
    N("NCLEX restraints. Try the least restrictive option first.", ROW('RESTRAINT RULES', 'Least restrictive first', c='green')),
    N("It needs a provider order, and never as needed.", ROW('RESTRAINT RULES', 'Order, never PRN', c='orange')),
    N("Two fingers should fit under it.", ROW('RESTRAINT RULES', 'Two fingers fit', c='cyan')),
    N("Check the client often, and release and check skin and circulation at least every two hours, per policy.", ROW('RESTRAINT RULES', 'Release, check', 'q2h+', c='yellow')),
], ['restraint', 'frame', 'quick-release', 'order', 'prn', 'fingers'], 'Restraints: 4 Rules #NCLEX',
   'Restraints: secure to the bed frame (not the side rail) with a quick-release knot, try the least restrictive option first, need a provider order (never PRN), two fingers should fit under, and release and check skin and circulation at least every 2 hours per policy.',
   ['Safety', 'NCLEXPrep'], end=0)

# ---------------- Jan 18 ----------------
add('2027-01-18', 'A', 'needlestick', 'NCLEX SAFETY', [
    N("You just stuck yourself with a used needle. The next minute matters.", B(('NEEDLESTICK', 'red'), ('NEXT MINUTE', 'white'))),
    S("My instinct is to squeeze it so it bleeds out.", B(('SQUEEZE', 'white'), ('IT?', 'orange'))),
    N("That instinct is wrong. Pause.", Q('You stick yourself with a used needle. FIRST?', ['Squeeze it to bleed', 'Wash with soap and water', 'Finish shift, then report', 'Pour bleach on it'], 1)),
    N("Wash it right away with soap and water. Don't squeeze or use bleach.", RV('Soap + water, no squeezing')),
    S("Then I can finish my shift?", B(('FINISH', 'white'), ('MY SHIFT?', 'yellow'))),
    N("No. NCLEX needlestick, three steps. Wash.", ROW('NEEDLESTICK', 'Wash with soap + water', c='green')),
    N("Report it to your supervisor right away.", ROW('NEEDLESTICK', 'Report right away', c='orange')),
    N("And get evaluated quickly. Medicine to prevent HIV works best within hours.", ROW('NEEDLESTICK', 'Get evaluated fast', 'within hours', c='red')),
], ['needle', 'soap', 'report', 'hours', 'squeeze', 'evaluated'], 'Needlestick: First 3 Steps #NCLEX',
   'Needlestick injury: wash right away with soap and water (no squeezing, no bleach), report to your supervisor immediately, and get evaluated quickly, since HIV post-exposure prophylaxis works best when started within hours (no later than 72 hours).',
   ['Safety', 'NCLEXPrep'], end=1)
add('2027-01-18', 'B', 'myasthenic-vs-cholinergic', 'NCLEX NEURO', [
    N("Same disease, same weakness. Opposite causes. Mix them up and you make it worse.", B(('SAME WEAKNESS', 'white'), ('OPPOSITE CAUSE', 'red'))),
    S("How can weakness have opposite causes?", B(('OPPOSITE', 'white'), ('CAUSES?', 'cyan'))),
    N("Too little medicine, or too much. Pause.", Q('Myasthenia gravis on pyridostigmine: drooling, small pupils, cramps, twitching. Likely?', ['Myasthenic crisis', 'Cholinergic crisis', 'Stroke', 'Low potassium'], 1)),
    N("Cholinergic crisis. Too much medicine.", RV('Too much medicine = cholinergic')),
    S("How do I tell them apart fast?", B(('TELL THEM', 'white'), ('APART?', 'yellow'))),
    N("NCLEX myasthenic versus cholinergic. Myasthenic means too little medicine.", VS(('MYASTHENIC', 'cyan'), ('CHOLINERGIC', 'orange'), 'L', 'Too little medicine')),
    N("Weakness gets worse.", VS(('MYASTHENIC', 'cyan'), ('CHOLINERGIC', 'orange'), 'L', 'Worsening weakness')),
    N("Cholinergic means too much. Drooling, tears, cramps, diarrhea, small pupils.", VS(('MYASTHENIC', 'cyan'), ('CHOLINERGIC', 'orange'), 'R', 'Drooling, cramps, small pupils')),
    N("Its antidote is atropine.", VS(('MYASTHENIC', 'cyan'), ('CHOLINERGIC', 'orange'), 'R', 'Antidote: atropine')),
    S("What do they have in common?", B(('IN', 'white'), ('COMMON?', 'yellow'))),
    N("Both can stop the breathing. Airway first.", B(('BOTH', 'white'), ('AIRWAY FIRST', 'red'))),
], ['cholinergic', 'myasthenic', 'atropine', 'airway', 'drooling', 'pupils'], 'Myasthenic vs Cholinergic Crisis #NCLEX',
   'Myasthenia gravis: myasthenic crisis = too little medication, worsening weakness. Cholinergic crisis = too much (drooling, tearing, cramps, diarrhea, small pupils, twitching); antidote atropine. Both can cause respiratory failure: airway first.',
   ['Neuro', 'NCLEXPrep'], end=2)

# ---------------- Jan 19 ----------------
add('2027-01-19', 'A', 'postop-urgent', 'NCLEX MED-SURG', [
    N("Day one after surgery. Four findings, and only one needs the provider now.", B(('ONLY ONE', 'red'), ('NEEDS A CALL', 'white'))),
    S("A fever of 37.8 sounds like infection to me.", B(('37.8 °C?', 'orange'), sub='infection?')),
    N("Common on day one. Pause.", Q('Day 1 after surgery. Which finding should the nurse report NOW?', ['Temp 37.8 °C', 'Incision pain 5 of 10', 'Urine 20 mL/h for 2 hours', 'Mild nausea'], 2)),
    N("Urine output of 20 an hour. Less than 30 milliliters an hour is a warning sign.", RV('Under 30 mL/h = report')),
    S("Why is the pee the emergency?", B(('WHY', 'white'), ('THE URINE?', 'yellow'))),
    N("It can mean low blood volume, bleeding, or failing kidneys.", B(('LOW VOLUME', 'red'), ('BLEEDING?', 'orange'))),
    S("Okay. What's the scariest one to see?", B(('SCARIEST', 'red'), ('ONE?', 'white'))),
    N("On NCLEX, it's evisceration. Organs coming through the incision.", B(('EVISCERATION', 'red'))),
    N("Cover with sterile gauze soaked in saline.", ROW('EVISCERATION', 'Sterile saline dressing', c='green')),
    N("Bend the knees, low Fowler's, and never push the organs back. Stay with the client and call the surgeon.", ROW('EVISCERATION', 'Knees bent, stay, call', c='orange')),
], ['20', '30', 'urine', 'evisceration', 'saline', 'report'], 'Post-Op: Which Finding Is Urgent? #NCLEX',
   'Day 1 after surgery, urine output under 30 mL/hour should be reported (possible low volume, bleeding or kidney problems). Evisceration: cover with sterile saline-soaked gauze, knees bent in low Fowler\'s, never push organs back, stay with the client and call the surgeon.',
   ['MedSurg', 'NCLEXPrep'], end=0)
add('2027-01-19', 'B', 'parkland-formula', 'NCLEX MED-SURG', [
    N("70 kilograms, 20 percent burns. The first 8 hours trip students up.", B(('70 KG', 'white'), ('20% BURN', 'orange'), sub='first 8 hours?')),
    S("Can't we just run fluids fast and see?", B(('JUST', 'white'), ('RUN FAST?', 'cyan'))),
    N("No. There's a formula: the NCLEX Parkland formula.", B(('PARKLAND', 'yellow'), ('FORMULA', 'white'))),
    N("4 milliliters, times kilograms, times percent burned. That's for 24 hours.", B(('4 × KG × %', 'yellow'), sub='lactated Ringer\'s, 24 hours')),
    N("Now pause. How much in the first 8 hours?", Q('70 kg, 20% burns, Parkland formula. How much in the FIRST 8 hours?', ['1,400 mL', '2,800 mL', '5,600 mL', '11,200 mL'], 1)),
    N("2,800. The total is 5,600, and half goes in the first 8 hours.", RV('Half of 5,600 = 2,800 mL')),
    S("And the other half?", B(('THE OTHER', 'white'), ('HALF?', 'orange'))),
    N("Over the next 16 hours.", VS(('FIRST 8 H', 'orange'), ('NEXT 16 H', 'cyan'), 'R', 'Other half')),
    S("Eight hours from when they arrive?", B(('FROM', 'white'), ('ARRIVAL?', 'yellow'))),
    N("That's the trap. From the time of the burn, not arrival.", B(('FROM THE BURN', 'red'), sub='not from arrival')),
], ['parkland', '2,800', '5,600', 'burn', 'half', '16'], 'Parkland Burn Formula #NCLEX',
   'Parkland formula: 4 mL x kg x %TBSA burned of lactated Ringer\'s over 24 hours. Half in the first 8 hours from the time of the burn (not arrival), the rest over the next 16. 70 kg, 20% = 5,600 mL; 2,800 mL in the first 8 hours. Adjust to urine output as ordered.',
   ['MedSurg', 'NCLEXPrep'], end=1)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'scripts'
    os.makedirs(out, exist_ok=True)
    for e in E:
        json.dump(e, open(f"{out}/{e['id']}.json", 'w'), indent=1)
    print(len(E), 'scripts')
