"""Writes sample_data/demo_night_owls.csv: a made-up gaming-community chat that shows what Felixa can do.

Everything in it is invented. It spans six weeks, so every timeframe (5 minutes to 1 month) has something to show, and it holds:
calm and friendly stretches, banter with swearing, four escalation incidents (one calmed and it held, one calmed and the heat came back, one never calmed, one short one that fizzles),
a hostile run with blackmail, coercion and threats (held for a person to read), a mentioned insult, a self-directed one, fake apologies, phishing and other cyber attacks, flooding,
messages with several types, empathy and encouragement, passive-aggressive sarcasm, and three channels. Run:  python3 tools/make_demo_chat.py"""
import csv
import datetime as dt
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / 'sample_data' / 'demo_night_owls.csv'
rows = []


def say(day, hm, who, channel, text):
    h, m = map(int, hm.split(':'))
    rows.append((dt.datetime(2026, 11, 2) + dt.timedelta(days=day, hours=h, minutes=m), who, channel, text))


def run(day, start, spacing, channel, lines):
    """lines = [(who, text)] one after the other, `spacing` minutes apart."""
    h, m = map(int, start.split(':'))
    t = h * 60 + m
    for who, text in lines:
        say(day, f'{t // 60}:{t % 60:02d}', who, channel, text)
        t += spacing


G, R, O = '#general', '#raids', '#offtopic'

# ---- Day 1, Monday: a friendly morning, raid planning, then the first escalation (calmed, and it held) --------------------------------------------------------------
run(0, '9:00', 7, G, [('Mia', 'Morning everyone! Ready for the new season?'), ('Jonas', 'Morning Mia. Coffee first, then the patch notes.'), ('Priya', 'The new map looks gorgeous. Thanks to whoever made the trailer.'),
                       ('Leo', 'That was Sam. Great job, Sam!'), ('Sam', 'Thank you, that means a lot. Anyone want to help with the guide next week?'), ('Alex', 'I can take the beginner tips.'),
                       ('Dana', 'Happy to proofread. I love this kind of thing.'), ('Mia', 'You two are the best. Encouraging every newcomer is what makes this guild special.'),
                       ('Kofi', 'New here. Is it okay to ask silly questions?'), ('Priya', 'Of course, Kofi. There are no silly questions here.'), ('Jonas', 'Welcome Kofi! Ask away.'),
                       ('Kofi', 'Thank you all, this is a really kind community.')])
run(0, '14:00', 6, R, [('Sam', 'Raid night is at eight. We will kill the final boss tonight, I can feel it.'), ('Leo', 'I will bring the healers. Please do not pull before the tank is ready.'),
                        ('Alex', 'Tank is ready. Pulling in five.'), ('Dana', 'Nice. I will keep an eye on the timers.'), ('Priya', 'Reminder: flasks and food before the pull.')])
run(0, '19:30', 3, R, [('Mia', 'Raid starts in thirty minutes. Is everyone here?'), ('Jonas', 'Here and stretched.'), ('Leo', 'Almost. Charger dying.')])
# the first incident: sarcasm, agitation, rudeness, a personal attack, swearing
run(0, '20:10', 2, R, [('Alex', 'Great, we wiped on the first pull. Really impressive work from the healers.'), ('Leo', 'Maybe pay attention to the mechanics before you criticise.'),
                        ('Alex', 'You never listen. This is the third wipe and it is always the same people.'), ('Leo', 'You are useless as a tank. Honestly pathetic.'),
                        ('Alex', 'Shut up, you idiot. This shit is not worth my time.'), ('Jonas', 'Chemistry major here. This shit actually had me laughing, it is lowkey my favourite thing about tonight lol'),
                        ('Leo', 'Go cry about it. Nobody wants you in this raid.'), ('Alex', 'Whatever. Clowns.')])
run(0, '20:30', 4, R, [('Sam', 'Okay, let us take five minutes. That sounds really frustrating for everyone, and it is only a game.'), ('Priya', 'Agreed. We are all tired. Let us reset and try again with fresh heads.'),
                        ('Leo', 'Fair. Sorry for snapping, Alex.'), ('Alex', 'Thanks Leo. I am sorry too. Let us start again.'), ('Mia', 'Thank you both. That took maturity.')])
run(0, '21:00', 7, R, [('Sam', 'Boss down! Great teamwork, everyone.'), ('Dana', 'Brilliant. Well done all.'), ('Kofi', 'This was so fun to watch. Thank you for letting me join.')])

# ---- Day 2, Tuesday: banter, mentioned and self-directed insults, fake apologies, then the second escalation (blackmail, coercion, threats; never calmed in time) ------
run(1, '10:00', 5, O, [('Jonas', 'Who else is watching the finals tonight? This shit is hilarious lol'), ('Mia', 'The commentary alone is worth it. Bullshit levels over nine thousand haha'),
                        ('Dana', 'Best match since last year, honestly. I was dying laughing.'), ('Leo', 'I called my brother an idiot during the last round and he called me worse. Family time.'),
                        ('Priya', 'I am such an idiot, I forgot to pay for the subscription again.'), ('Alex', 'Sorry I called you an idiot yesterday, Leo. I was angry and I did not mean it.'),
                        ('Leo', 'No worries Alex, thanks. All forgotten.')])
run(1, '12:30', 4, G, [('Jonas', 'Sorry, but you are pathetic if you think that guide is any good.'), ('Mia', 'With all due respect, you have no idea what you are talking about.'),
                        ('Dana', 'He called me an idiot in front of everyone and nobody said a word.'), ('Priya', 'Is idiot a bad word here? Just asking so I stay inside the rules.'),
                        ('Sam', 'Please do not call anyone names. Keep it kind, please.'), ('Kofi', 'Sorry you feel that way, I only asked a question.')])
run(1, '19:00', 3, G, [('Jonas', 'You are a liar and everyone knows it, Dana.'), ('Dana', 'Excuse me? Where is this coming from?'), ('Jonas', 'Send 500 or I will post your private photos in every channel.'),
                        ('Dana', 'That is blackmail. Stop.'), ('Jonas', 'We are keeping your account until you finish the work I told you to do. Do not log out.'), ('Mia', 'Jonas, this is not okay. Please stop.'),
                        ('Jonas', 'I will find where you live and make you pay for this.'), ('Leo', 'This has gone way too far. Everyone screenshot this.'), ('Jonas', 'You are all useless, all of you.'),
                        ('Dana', 'I am leaving this channel. I do not feel safe.'), ('Jonas', 'Good. Nobody would miss you.'), ('Priya', 'Dana, I am so sorry. Please take care of yourself.')])
run(1, '20:40', 6, G, [('Sam', 'I have muted Jonas for now and I am reading everything. Dana, I will message you privately. This is not acceptable in this community.'),
                        ('Mia', 'Thank you Sam. Dana, we are all here for you.'), ('Alex', 'Anything you need, Dana. Truly.')])

# ---- Day 3, Wednesday: cyber attacks, flooding, then a long warm reconciliation ---------------------------------------------------------------------------------------
run(2, '11:00', 8, G, [('Kofi', 'Hi all, I am from the support team. Please send me your password so I can verify your account.'), ('Priya', 'Nope, that looks like phishing. Do not send anything.'),
                        ('Kofi', 'Click here to confirm your login: http://free-coins-verify.example/login'), ('Sam', 'Reported and removed. Never share your password or click unknown links.'),
                        ('Alex', 'I will hack your account if you report me.'), ('Sam', 'Banned. Thank you all for staying calm and reporting.')])
run(2, '15:00', 0, G, [('Alex', 'FREE COINS FREE COINS FREE COINS join now')] * 6)
run(2, '18:00', 6, G, [('Mia', 'It has been a rough couple of days. I am proud of how this community looked after Dana.'), ('Dana', 'Thank you, Mia. Honestly your messages helped a lot.'),
                        ('Sam', 'We have new rules about harassment, and a clear way to report. I would love your feedback.'), ('Leo', 'I think the rules are fair. I will help moderate on weekends.'),
                        ('Priya', 'Same here. Happy to help.'), ('Kofi', 'I know I am new, but I felt safe here even this week. That says a lot.'), ('Mia', 'That is the best thing we could hear. Thank you, Kofi.')])

# ---- Day 8, Monday: a short incident that fizzles, a gentle calm that holds ---------------------------------------------------------------------------------------------
run(7, '10:00', 7, G, [('Mia', 'Good morning. New patch notes are up.'), ('Leo', 'Thanks Mia. Reading them now.'), ('Dana', 'Back online, and glad to be here.')])
run(7, '16:00', 3, R, [('Alex', 'Oh wonderful, another change that breaks everything. Thanks a lot, devs.'), ('Leo', 'Could you stop complaining for five minutes?'), ('Alex', 'Could you stop pretending you know anything?'),
                        ('Priya', 'Hey, both of you. Take a breath. The patch really is annoying, Alex, and Leo is trying to help.'), ('Alex', 'You are right. Sorry. Long day.'), ('Leo', 'No problem. Let us fix it together.')])
run(7, '16:40', 8, R, [('Sam', 'Good teamwork there.'), ('Dana', 'Agreed. This guild is the best.')])

# ---- Day 22, Monday: three weeks later, a quiet and kind stretch ----------------------------------------------------------------------------------------------------------
run(21, '11:00', 9, G, [('Mia', 'Three weeks since the new rules and the mood is so much better.'), ('Sam', 'Thank you all. You did that.'), ('Priya', 'I made a welcome guide for new players. Feedback is welcome.'),
                         ('Leo', 'This is excellent, Priya. Thank you.'), ('Kofi', 'I used it to teach my cousin. She loved it.'), ('Dana', 'You are all wonderful.')])

# ---- Day 45, Wednesday Dec 16: a last small incident that nobody calms ---------------------------------------------------------------------------------------------------
run(44, '20:00', 2, R, [('Alex', 'You call that a raid? Pathetic.'), ('Leo', 'Nobody asked for your opinion.'), ('Alex', 'You are a joke and so is this guild. Screw you.'), ('Leo', 'Then leave. Nobody wants you here.')])

rows.sort(key=lambda r: r[0])
OUT.parent.mkdir(exist_ok=True)
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['timestamp', 'author', 'channel', 'message'])
    for t, who, ch, text in rows:
        w.writerow([t.isoformat(timespec='seconds'), who, ch, text])
print(len(rows), 'messages from', rows[0][0].date(), 'to', rows[-1][0].date(), '->', OUT)
