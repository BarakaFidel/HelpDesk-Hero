import random

RANKS = [
    (0, "Intern on the Phones"),
    (40, "Tier 1 Tech"),
    (80, "Tier 2 Tech"),
    (110, "Help Desk Hero"),
]

TICKETS = [
    {
        "from": "Dave (Accounts)",
        "msg": "I can't log in. It says my account is locked!",
        "options": [
            "Tell him to buy a new PC",
            "Verify his identity, then unlock the account in Active Directory",
            "Reset every password in the company",
            "Ignore it, he'll figure it out",
        ],
        "answer": 2,
        "why": "Always verify identity first, then unlock the account.",
    },
    {
        "from": "Priya (HR)",
        "msg": "I got an email from 'IT' asking for my password. Is it real?",
        "options": [
            "Yes, send them your password",
            "Reply and ask who they are",
            "Don't click anything. Report it as phishing and tell her IT never asks for passwords",
            "Forward it to the whole office",
        ],
        "answer": 3,
        "why": "Never share passwords. Report phishing and don't engage.",
    },
    {
        "from": "Mick (Sales)",
        "msg": "I have no internet. Everyone else seems fine.",
        "options": [
            "Check the cable and Wi-Fi, then run ipconfig for an IP address",
            "Reinstall Windows",
            "Replace the router",
            "Tell him to work offline for a week",
        ],
        "answer": 1,
        "why": "Start with the basics: cable, Wi-Fi, then check the IP settings.",
    },
    {
        "from": "Sarah (Reception)",
        "msg": "The printer says offline but it's switched on.",
        "options": [
            "Buy a new printer",
            "Restart the print spooler and check the printer's network connection",
            "Tell her to hand-write everything",
            "Delete the printer driver for the whole company",
        ],
        "answer": 2,
        "why": "Check the connection, then restart the spooler. It's usually the quickest fix.",
    },
    {
        "from": "Jono (Marketing)",
        "msg": "My laptop is SO slow today.",
        "options": [
            "Check Task Manager for what's using CPU, RAM or disk",
            "Throw it in a lake",
            "Install five different 'speed booster' apps",
            "Tell him it's normal",
        ],
        "answer": 1,
        "why": "Task Manager shows the cause before you change anything.",
    },
    {
        "from": "Linda (Boss)",
        "msg": "I need access to the shared finance folder. Now.",
        "options": [
            "Give her admin on every PC",
            "Check that she's approved, then add her to the correct security group",
            "Copy the folder to her desktop",
            "Share the admin password",
        ],
        "answer": 2,
        "why": "Use groups and least privilege. Get approval, then grant only what's needed.",
    },
    {
        "from": "Tom (Warehouse)",
        "msg": "Outlook keeps asking for my password again and again.",
        "options": [
            "Check if his password recently changed and re-sign in or update stored credentials",
            "Buy him a new keyboard",
            "Delete his mailbox",
            "Switch off all email for the day",
        ],
        "answer": 1,
        "why": "A repeated prompt usually means a changed password or stale saved credentials.",
    },
    {
        "from": "Aisha (Finance)",
        "msg": "My PC just showed a blue screen and restarted!",
        "options": [
            "Ignore it. It was probably nothing",
            "Note the stop code, check Event Viewer and recent updates or drivers",
            "Format the hard drive immediately",
            "Tell her to hit it",
        ],
        "answer": 2,
        "why": "The stop code and event logs show what went wrong.",
    },
    {
        "from": "Ben (New Starter)",
        "msg": "I can't reach the shared drive.",
        "options": [
            "Check he's in the right group and that the drive is mapped",
            "Give him everyone's password",
            "Tell him to work from his phone",
            "Disable the firewall",
        ],
        "answer": 1,
        "why": "Check group membership and the drive mapping first.",
    },
    {
        "from": "Kim (Director)",
        "msg": "My MFA prompt keeps popping up and I didn't try to log in!",
        "options": [
            "Approve it so it stops",
            "Do not approve it. Reset her password, check sign-in logs, and report a possible attack",
            "Turn off MFA",
            "Ignore it",
        ],
        "answer": 2,
        "why": "Unexpected MFA prompts can mean someone has her password. Never approve them.",
    },
]


def rank(score):
    title = RANKS[0][1]
    for pts, name in RANKS:
        if score >= pts:
            title = name
    return title


def play():
    print("\n=== HELP DESK HERO ===")
    print("Fix the right problems. Keep users happy. Don't run out of patience!\n")
    name = input("Enter your name, tech: ").strip() or "Tech"
    score, patience = 0, 3
    queue = TICKETS[:]
    random.shuffle(queue)

    for i, t in enumerate(queue, 1):
        if patience <= 0:
            break
        print(f"\n--- Ticket {i}/{len(queue)} | Patience: {'*' * patience} | Score: {score} ---")
        print(f"{t['from']}: \"{t['msg']}\"")
        for n, opt in enumerate(t["options"], 1):
            print(f"  {n}. {opt}")

        choice = 0
        while choice not in (1, 2, 3, 4):
            try:
                choice = int(input("Your fix (1-4): "))
            except ValueError:
                pass

        if choice == t["answer"]:
            score += 10
            print(f"✅ Nice one, {name}! +10. {t['why']}")
        else:
            patience -= 1
            print(f"❌ Not quite. -1 patience. {t['why']}")

    print("\n=== SHIFT OVER ===")
    if patience <= 0:
        print("The users have revolted. You're off the phones!")
    print(f"{name}, final score: {score}. Rank: {rank(score)}")


if __name__ == "__main__":
    play()
    while input("\nPlay again? (y/n): ").lower().startswith("y"):
        play()