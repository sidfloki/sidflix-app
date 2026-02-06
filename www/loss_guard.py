# Loss Guard - Risk Control Tool
# Educational / Decision Support Only

MAX_DAILY_LOSS = 20.0     # الحد الأقصى للخسارة
BET_AMOUNT = 5.0          # قيمة الرهان
MAX_LOSS_STREAK = 3       # أقصى سلسلة خسائر متتالية

total_loss = 0.0
loss_streak = 0
rounds = 0

print("Loss Guard Started")
print("-------------------")
print(f"Max Daily Loss: {MAX_DAILY_LOSS}")
print(f"Bet Amount: {BET_AMOUNT}")
print(f"Max Loss Streak: {MAX_LOSS_STREAK}")
print("-------------------\n")

while True:
    rounds += 1
    result = input(f"Round {rounds} result (w = win / l = loss / q = quit): ").strip().lower()

    if result == 'q':
        print("\nSession ended by user.")
        break

    if result == 'l':
        total_loss += BET_AMOUNT
        loss_streak += 1
        print(f"LOSS | Total Loss: {total_loss} | Loss Streak: {loss_streak}")

    elif result == 'w':
        loss_streak = 0
        print("WIN | Loss streak reset")

    else:
        print("Invalid input. Use w / l / q.")
        rounds -= 1
        continue

    # شروط الإيقاف
    if total_loss >= MAX_DAILY_LOSS:
        print("\nSTOP: Daily loss limit reached.")
        break

    if loss_streak >= MAX_LOSS_STREAK:
        print("\nSTOP: Maximum loss streak reached.")
        break

print("\nRecommendation: Do not continue playing today.")
