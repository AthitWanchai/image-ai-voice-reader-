import asyncio
import edge_tts
import pygame
import os
import re
import sys
import argparse
import msvcrt

# Voice configuration
VOICE = "th-TH-PremwadeeNeural"
OUTPUT_FILE = "output.mp3"

def clean_html(text):
    """Remove HTML tags and clean up text."""
    clean = re.sub(r'<[^>]*>', '', text)
    clean = clean.replace('&nbsp;', ' ')
    clean = re.sub(r'\s+', ' ', clean).strip()
    return clean

async def text_to_speech(text, rate_val, pitch_val):
    """Convert text to speech and save as mp3."""
    rate_str = f"{'+' if rate_val >= 0 else ''}{rate_val}%"
    pitch_str = f"{'+' if pitch_val >= 0 else ''}{pitch_val}Hz"
    
    print(f"\n[AI] กำลังเตรียมเสียง... (ความเร็ว: {rate_str} | ระดับเสียง: {pitch_str})")
    communicate = edge_tts.Communicate(text, VOICE, rate=rate_str, pitch=pitch_str)
    await communicate.save(OUTPUT_FILE)

def play_audio():
    """Play audio with interactive controls."""
    pygame.mixer.music.load(OUTPUT_FILE)
    pygame.mixer.music.play()
    
    paused = False
    print("--- ควบคุม: [P] พัก/เล่น | [U] เร็วขึ้น | [D] ช้าลง | [S] หยุด ---")
    
    while pygame.mixer.music.get_busy() or paused:
        if msvcrt.kbhit():
            key = msvcrt.getch().decode('utf-8').lower()
            if key == 'p':
                if paused:
                    pygame.mixer.music.unpause()
                    paused = False
                    print(">> เล่นต่อ...")
                else:
                    pygame.mixer.music.pause()
                    paused = True
                    print(">> พักเสียงไว้")
            elif key == 'u':
                return "up"
            elif key == 'd':
                return "down"
            elif key == 's':
                pygame.mixer.music.stop()
                return "stop"
        
        pygame.time.Clock().tick(10)
    return "end"

async def main():
    parser = argparse.ArgumentParser(description="AI Text-to-Speech Reader")
    parser.add_argument("file", nargs="?", help="Path to the text/html file")
    args = parser.parse_args()

    if args.file and os.path.exists(args.file):
        with open(args.file, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        print("กรุณาวางเนื้อหาแล้วกด Enter 2 ครั้ง:")
        lines = []
        while True:
            line = sys.stdin.readline()
            if not line or line.strip() == "": break
            lines.append(line)
        content = "".join(lines)

    if not content.strip(): return

    text = clean_html(content)
    rate = 0
    pitch = 0
    
    pygame.mixer.init()
    
    try:
        while True:
            await text_to_speech(text, rate, pitch)
            result = play_audio()
            
            if result == "up":
                rate += 10
                print(f">> ปรับความเร็วเพิ่มเป็น: {rate}%")
                pygame.mixer.music.stop()
                continue
            elif result == "down":
                rate -= 10
                print(f">> ปรับความเร็วลดลงเหลือ: {rate}%")
                pygame.mixer.music.stop()
                continue
            elif result == "stop" or result == "end":
                break
    finally:
        pygame.mixer.quit()
        if os.path.exists(OUTPUT_FILE):
            try: os.remove(OUTPUT_FILE)
            except: pass

if __name__ == "__main__":
    asyncio.run(main())
