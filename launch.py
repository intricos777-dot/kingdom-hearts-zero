#!/usr/bin/env python3
import json, os, sys, time, subprocess
os.chdir("/home/sin/Projects/kingdom-hearts-zero")

# Load intro screen
intro = json.load(open("/home/sin/Projects/kingdom-hearts-zero/screens/intro_screen.json"))
print("=" * 60)
print("  " + intro["title"])
print("  " + intro["subtitle"])
print("=" * 60)
print()
for opt in intro["menu_options"]:
    print("  > " + opt)
print()
print("  Version: " + intro["version"])
print("  " + intro["copyright"])
print()

# Load worlds
world_count = 0
for f in sorted(os.listdir("/home/sin/Projects/kingdom-hearts-zero/worlds")):
    if f.endswith(".json"):
        w = json.load(open("/home/sin/Projects/kingdom-hearts-zero/worlds/" + f))
        world_count += len(w.get("worlds", []))
print("Worlds loaded:", world_count)

# Load NPCs
npc_count = 0
for f in sorted(os.listdir("/home/sin/Projects/kingdom-hearts-zero/npcs")):
    if f.endswith(".json"):
        n = json.load(open("/home/sin/Projects/kingdom-hearts-zero/npcs/" + f))
        npc_count += n.get("npc_count", len(n.get("npcs", [])))
print("NPCs loaded:", npc_count)

# Load quests
quest_count = 0
qdir = "/home/sin/Projects/kingdom-hearts-zero/quests"
if os.path.exists(qdir):
    for f in sorted(os.listdir(qdir)):
        if f.endswith(".json"):
            q = json.load(open(qdir + "/" + f))
            quest_count += len(q.get("quests", []))
print("Quests loaded:", quest_count)

print()
print("Game ready. Press Ctrl+C to exit.")
print()


# Attempt to launch world renderer
binary = "/home/sin/Projects/twilight-elysium/build/te-sdl2-world"
if os.path.exists(binary):
    print("Launching world renderer...")
    subprocess.run([binary], check=False)
else:
    print("Renderer not available. Data loaded successfully.")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nExiting game. Goodbye!")
    sys.exit(0)
