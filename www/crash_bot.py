import random
import time
from colorama import Fore, init

init()

balance = 100.0
bet = 5.0
cashout = 2.0

print(Fore.CYAN + "🚀 Crash Bot Simulator Started\n")

while balance >= bet:
    print(Fore.YELLOW + f"💰 Balance: {balance:.2f}")
    print(Fore.WHITE + "🎲 Starting round...")
    
    time.sleep(1)

    crash_point = round(random.uniform(1.0, 10.0), 2)
    print(Fore.MAGENTA + f"📉 Crash at: {crash_point}x")

    if crash_point >= cashout:
        win = bet * cashout
        balance += win - bet
        print(Fore.GREEN + f"✅ Win! +{win - bet:.2f}")
    else:
        balance -= bet
        print(Fore.RED + f"❌ Lost -{bet}")

    print("-" * 30)
    time.sleep(2)

print(Fore.RED + "⛔ Balance too low. Bot stopped.")
