# -*- coding: utf-8 -*-
"""迟到2小时的完美借口生成器"""
import random

EXCUSES = [
    "My alarm clock had a timezone meltdown. It thought I was in Tokyo. Tokyo is 14 hours ahead. I woke up confused but well-rested.",
    "I spent 45 minutes explaining to my smart speaker why it was wrong about the weather, then another hour arguing with it about my commute.",
    "My phone insisted I was already at work. I trusted it. I was actually at home. My phone is a liar.",
    "A raccoon staged a sit-in on my doormat. Negotiations are still ongoing. I couldn\'t just step over him. That would be rude.",
    "My cat looked at me exactly wrong this morning. I had to stay in bed and apologize. You understand.",
    "I accidentally replied-all to a company-wide email with the wrong kind of attachment. Legal is reviewing. I\'m reviewing my life.",
    "I spent the last two hours on hold with my internet provider. They kept saying someone would call back. They never did. Now I\'m here.",
    "I discovered my apartment building has a fourth floor. I\'ve lived here three years. I had to explore. You would have done the same.",
    "My coffee machine refused to brew until I had a serious conversation with it about its life choices. We\'re both better people now.",
    "I was abducted by my own reflection this morning. It took two hours to convince the mirror I was the real me.",
]

def main():
    print(random.choice(EXCUSES))

if __name__ == "__main__":
    main()
