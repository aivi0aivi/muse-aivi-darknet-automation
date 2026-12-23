# -*- coding: utf-8 -*-
"""AI Agents in Hacking series 5 longs — Boss order 22 Dec 2026.
Original scripts (not a reference copy), Style 2 Dark Neon, Voice 1.
Usage: python3 ai_agent_series_pipeline.py <part1..part5|all> <stage|prep>
Rendering via a separate queue script (flock lock)."""
import sys, os, json
import importlib.util
_spec = importlib.util.spec_from_file_location('base', os.path.expanduser('~/workspace/faceless-reel-studio/team_b_longs_2026-12-22_pipeline.py'))
base = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(base)

WAJAH = 'this is a technical AI agent / hacking automation topic, not scam-awareness or a process guide'
PROJECTS = {
 'ai-agent-part1': dict(script='AIVI-Long-Script-AI-Agent-Hacking-Part1-2026-12-22.md', n=62,
   topic='AI AGENT HACKING', out='AIVI-Long-AI-Agent-Hacking-Part1-Dimaag-Haath-Loop',
   title='AI Agent Hacking Mein Kya Hota Hai? Dimaag, Haath Aur Loop Samjho! | Part 1',
   style_wajah=WAJAH, thumb_lines=[('AGENT =', '#F8FAFC'), ('DIMAAG+HAATH?', '#EF4444')],
   thumb_kick='chatbot vs agent?', thumb_emoji='🤖', thumb_label='AI AGENT', thumb_sub='loop samjho', thumb_pill='PART 1',
   desc='Chatbot sirf bolta hai, agent kaam karta hai! Is video mein samjho AI agent hacking mein kya hota hai — LLM matlab dimaag, tools matlab haath, aur agent loop: socho, tool chalao, result dekho, agla step lo. Lab ki misal, galti aur hallucination ka risk, human control aur permission wali safety bhi poori samjhayi hai.\nYe series sirf educational hai. Testing sirf apne lab mein ya likhit permission ke saath karein.\nAgla part: Bug Bounty Automation Agent.\n#AIAgent #CyberSecurity #EthicalHacking #AIVIDarknet',
   tags='ai agent hacking, ai agent kya hai, llm agent, chatbot vs agent, cyber security hindi, ethical hacking hindi, aivi darknet',
   pinned='Tumhe chatbot aur agent ka farak samajh aaya? Comment mein likho AGENT, aur batao agla part bug bounty par dekho ge?'),
 'ai-agent-part2': dict(script='AIVI-Long-Script-AI-Agent-Bug-Bounty-Part2-2026-12-22.md', n=60,
   topic='BUG BOUNTY AGENT', out='AIVI-Long-AI-Agent-Bug-Bounty-Part2-Asli-Sach',
   title='AI Agent Bug Dhundhega? Bug Bounty Automation Ka Asli Sach! | Part 2',
   style_wajah=WAJAH, thumb_lines=[('AGENT BUG', '#F8FAFC'), ('DHUNDHEGA?', '#EF4444')],
   thumb_kick='permission pehle!', thumb_emoji='🐞', thumb_label='BUG BOUNTY', thumb_sub='asli sach', thumb_pill='PART 2',
   desc='Kya AI agent khud bug dhundh sakta hai? Is video mein bug bounty automation ka asli sach — permission aur scope pehle, recon aur map, auth aur IDOR ka concept sirf apne test accounts se, false positive, theoretical bug vs real impact, aur human verify kyun sabse zaroori hai.\nSirf educational. Bina permission kisi site par testing mat karo.\n#AIAgent #BugBounty #CyberSecurity #AIVIDarknet',
   tags='bug bounty automation, ai agent bug bounty, idor concept, recon, ethical hacking hindi, cyber security hindi, aivi darknet',
   pinned='Tum bug bounty seekh rahe ho ya abhi shuru karna hai? Comment mein apna level likho!'),
 'ai-agent-part3': dict(script='AIVI-Long-Script-Skill-File-MCP-Part3-2026-12-22.md', n=63,
   topic='SKILL FILE + MCP', out='AIVI-Long-Skill-File-MCP-Part3-Agent-Ko-Tool-Sikhao',
   title='Skill File + MCP Kya Hai? AI Agent Ko Burp Chalana Kaise Sikhaye! | Part 3',
   style_wajah=WAJAH, thumb_lines=[('SKILL FILE', '#F8FAFC'), ('+ MCP?', '#38BDF8')],
   thumb_kick='agent ko tool sikhao', thumb_emoji='🔌', thumb_label='SKILL + MCP', thumb_sub='Burp connect', thumb_pill='PART 3',
   desc='Agent ko rules kaise sikhaye aur tool se kaise jodein? Skill file matlab agent ki method wali copy, MCP matlab tool jodne ka plug. Burp jaisi tool connect karne ka concept, token waste rokna, minimum permission aur approval gate wali safety — sab simple Hinglish mein.\nSirf apne lab aur permission wale scope mein practice karo.\n#MCP #AIAgent #BurpSuite #CyberSecurity #AIVIDarknet',
   tags='skill file kya hai, mcp kya hai, model context protocol, ai agent tools, burp suite hindi, cyber security hindi, aivi darknet',
   pinned='Skill file aur MCP mein konsa hissa sabse naya laga? Comment mein batao!'),
 'ai-agent-part4': dict(script='AIVI-Long-Script-AI-Model-Choice-Part4-2026-12-22.md', n=61,
   topic='AI MODEL CHOICE', out='AIVI-Long-AI-Model-Choice-Part4-Galat-Choice-Paisa-Waste',
   title='Konsa AI Model Choose Karein? Galat Choice = Paisa Waste! | Part 4',
   style_wajah=WAJAH, thumb_lines=[('KONSA AI', '#F8FAFC'), ('MODEL?', '#FACC15')],
   thumb_kick='galat choice = paisa waste', thumb_emoji='🧠', thumb_label='MODEL CHOICE', thumb_sub='cost samjho', thumb_pill='PART 4',
   desc='Sabse mahanga model hamesha sahi nahi hota! Context window, token aur API cost ka concept, free vs paid, coding/research/security seekhne ke hisaab se model choice, aur 5 cost-control tips. Keematein badalti rehti hain, hamesha official page par taaza jaankari dekho.\n#AIModel #AIAgent #CyberSecurity #AIVIDarknet',
   tags='konsa ai model, ai model choose, context window, token cost, api cost, ai agent hindi, cyber security hindi, aivi darknet',
   pinned='Tum konsa AI model use karte ho aur kis kaam ke liye? Comment mein likho!'),
 'ai-agent-part5': dict(script='AIVI-Long-Script-AI-Agent-Roadmap-Part5-2026-12-22.md', n=63,
   topic='AGENT ROADMAP', out='AIVI-Long-AI-Agent-Roadmap-Part5-Pehle-Safety',
   title='Apna AI Security Agent Setup Roadmap + Safety | Galti Mat Karna! | Part 5',
   style_wajah=WAJAH, thumb_lines=[('AI AGENT', '#F8FAFC'), ('SETUP?', '#22C55E')],
   thumb_kick='pehle safety!', thumb_emoji='🛡️', thumb_label='ROADMAP', thumb_sub='checklist ke saath', thumb_pill='PART 5',
   desc='Apna AI security agent setup karna hai toh pehle safety roadmap samjho — lab se shuru, scope aur permission, cost control, report verify, 5 aam galtiyon se bachaav aur final 10-point checklist. Series ka recap bhi isi video mein hai.\nSirf educational, testing sirf apne lab ya likhit permission se.\n#AIAgent #CyberSecurity #EthicalHacking #AIVIDarknet',
   tags='ai security agent setup, ai agent roadmap, agent safety, cyber security hindi, ethical hacking hindi, aivi darknet',
   pinned='Checklist ka konsa point tum sabse pehle follow karoge? Comment mein number likho!'),
}

def pack(name, cfg):
    t = json.load(open(os.path.join(base.STUDIO, 'scenes', name, 'timings.json')))
    total = t['total']
    thumb_text = ' '.join(x for x, _ in cfg['thumb_lines'])
    txt = f"""STATUS: Final Check pending — AI Agents in Hacking series, Boss order 22 Dec 2026. Original script, not a reference copy. Style 2 Dark Neon Terminal — reason: {cfg['style_wajah']}. Voice 1 FINAL (TTS id {base.VOICE}, hi, speed 95), screen copy in Indian Hinglish, no footer. Duration ~{int(total//60)}:{int(total%60):02d} ({cfg['n']} scenes). No final/upload without Final Check APPROVED.
--------------------------------------------------

AIVI DARKNET - Upload Pack (Long Video)
=======================================

Channel: AIVI DARKNET (@AIVIDARKNET)
Video file: {cfg['out']}.mp4
Thumbnail file: {cfg['out']}-Thumbnail.jpg
Thumbnail text: {thumb_text} (small text: {cfg['thumb_sub']})
Upload settings: made-for-kids No, AI/altered-content disclosure Yes, Hindi, Education, comments on.

TITLE:
{cfg['title']}

DESCRIPTION:
{cfg['desc']}

TAGS:
{cfg['tags']}

PINNED COMMENT:
{cfg['pinned']}
"""
    out = os.path.join(base.FILES, cfg['out'] + '-Upload-Pack.txt')
    open(out, 'w', encoding='utf-8').write(txt)
    print(name, 'pack', out)

if __name__ == '__main__':
    name, stage = sys.argv[1], sys.argv[2]
    names = list(PROJECTS) if name == 'all' else [name]
    for nm in names:
        cfg = PROJECTS[nm]
        if stage == 'prep':
            for st in ['data', 'voice', 'build', 'html', 'thumb']:
                print('===', nm, st, flush=True); base.STAGES[st](nm, cfg)
            pack(nm, cfg)
        elif stage == 'pack':
            pack(nm, cfg)
        else:
            base.STAGES[stage](nm, cfg)
