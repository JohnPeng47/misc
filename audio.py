#!/usr/bin/env python3
import time
import sys

# Format: (speaker, start_time, duration, japanese_line, romaji, english)
segments = [
    ("ME", 35, 3, 
     "お ドナルドくん",
     "O Donarudo-kun",
     None),
    
    ("DONALD", 39, 4, 
     "ジョン、聞いてくれ、君の助けが必要なんだ",
     "Jon, kiite kure, kimi no tasuke ga hitsuyou nanda",
     "John, listen to me, I need your help"),
    
    ("ME", 42, 4, 
     "お、お、ドナルドくんのためなら何でも",
     "O, o, Donarudo-kun no tame nara nan demo",
     None),
    
    ("DONALD", 46, 7, 
     "民主党が... 民主党が僕を閉じ込めたんだ...\nクリスタル次元に...",
     "Minshutou ga... Minshutou ga boku wo tojikometanda...\nKurisutaru jigen ni...",
     "The Democrats... They got me Johnn ... They got trapped In the crystal dimension..."),
    
    ("ME", 54, 6, 
     "えっ ドナルドくん... クリスタル次元？？？",
     "Eh Donarudo-kun... KURISUTARU JIGEN???",
     None),
    
    ("DONALD", 61, 9, 
     "秘密ファイルは... 僕のウェブサイトにある...\n急いでジョン... 君の助けが必要だ...\nアメリカには君の助けが必要なんだ",
     "Himitsu fairu wa... boku no webusaito ni aru...\nIsoide Jon... kimi no tasuke ga hitsuyou da...\nAmerika niwa kimi no tasuke ga hitsuyou nanda",
     "The secret files are on my website... I need your help John...\n America needs your help"),
    
    ("ME", 71, 11, 
     "???",
     "(your reaction line here)",
     None),
]

def run_countdown():
    print("\n" + "="*60)
    print("  🎙️  CRYSTAL DIMENSION RECORDING TIMER  🎙️")
    print("="*60 + "\n")
    
    input("Press ENTER to start (begins at 0:35)...")
    print("\nStarting in 3...")
    time.sleep(1)
    print("2...")
    time.sleep(1)
    print("1...")
    time.sleep(1)
    print("GO!\n")
    
    for segment in segments:
        speaker, start, duration, jp_line, romaji = segment[:5]
        english = segment[5] if len(segment) > 5 else None
        
        # Display who's up
        color = "\033[92m" if speaker == "ME" else "\033[94m"  # green for ME, blue for DONALD
        reset = "\033[0m"
        bold = "\033[1m"
        
        print(f"\n{color}{'='*60}")
        print(f"  {speaker}'S TURN - {duration} seconds")
        print(f"{'='*60}{reset}\n")
        
        # Show the lines
        print(f"{bold}{jp_line}{reset}")
        print(f"\033[90m{romaji}{reset}")
        if english:
            print(f"\033[93m{english}{reset}")
        print()
        
        # Countdown
        for remaining in range(duration, 0, -1):
            bar_filled = duration - remaining
            bar_empty = remaining
            bar = "█" * bar_filled + "░" * bar_empty
            sys.stdout.write(f"\r  {color}[{bar}] {remaining}s{reset}   ")
            sys.stdout.flush()
            time.sleep(1)
        
        print(f"\r  ✓ {speaker} DONE!                    \n")
        time.sleep(0.3)  # tiny breath between segments
    
    print("\n" + "="*60)
    print("  🎬 ALL SEGMENTS COMPLETE! 🎬")
    print("  Total runtime: ~47 seconds (0:35 - 1:22)")
    print("="*60 + "\n")

if __name__ == "__main__":
    try:
        run_countdown()
    except KeyboardInterrupt:
        print("\n\nStopped.")
