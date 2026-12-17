import os

LINE = "SUBJECTS: 1) {{firstName}}, quick idea for {{company}} 2) Saw {{trigger}} — thought of {{painPoint}} 3) Cut {{metric}} in 15 min?\n\nHi {{firstName}},\nSaw {{company}} {{trigger: hired/launched/posted about X}}. Most {{role}}s tell us {{painPoint}} costs them {{cost}} every week.\nWe help {{similarCompany}} fix that with {{product}}: {{one-line benefit, no hype}}.\nWorth a look? Reply 'send' and I'll share a 2-minute, no-pitch teardown of {{theirPage/process}} — no call needed.\n— {{yourName}}, {{title}}\n\nFOLLOW-UP (day 3): {{firstName}}, floating this up. If {{painPoint}} isn't a priority, reply 'later' and I'll close the loop. If it is, reply 'send' for the teardown."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
