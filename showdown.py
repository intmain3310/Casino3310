import random

players = ["亞太賭神 高進 🇭🇰", "法國賭神 皮耶 🇫🇷"]
suits = ['♠', '♥', '♦', '♣']
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
rank_values = {r: i for i, r in enumerate(ranks, 2)}

def create_deck():
    return [r + s for s in suits for r in ranks]

def deal_hand(deck, n=5):
    random.shuffle(deck)
    return [deck.pop() for _ in range(n)]

def evaluate_hand(hand):
    values = sorted([rank_values[c[:-1]] for c in hand], reverse=True)
    suits_set = [c[-1] for c in hand]
    is_flush = len(set(suits_set)) == 1
    is_straight = max(values) - min(values) == 4 and len(set(values)) == 5
    counts = {v: values.count(v) for v in values}
    count_values = sorted(counts.values(), reverse=True)

    if is_straight and is_flush and max(values) == 14:
        rank = 10; name = "皇家同花順 👑"
    elif is_straight and is_flush:
        rank = 9; name = "同花順 🌈"
    elif 4 in count_values:
        rank = 8; name = "四條 💣"
    elif 3 in count_values and 2 in count_values:
        rank = 7; name = "葫蘆 🍯"
    elif is_flush:
        rank = 6; name = "同花 💎"
    elif is_straight:
        rank = 5; name = "順子 🔥"
    elif 3 in count_values:
        rank = 4; name = "三條 🎯"
    elif count_values.count(2) == 2:
        rank = 3; name = "兩對 ✌️"
    elif 2 in count_values:
        rank = 2; name = "一對 🤝"
    else:
        rank = 1; name = "高牌 🃏"
    return (rank, values, name)

def compare_hands(hand1, hand2):
    rank1, vals1, name1 = evaluate_hand(hand1)
    rank2, vals2, name2 = evaluate_hand(hand2)
    if rank1 != rank2:
        winner = 0 if rank1 > rank2 else 1
    else:
        winner = 0 if vals1 > vals2 else 1
    return winner, name1, name2

def showdown():
    deck = create_deck()
    hand1 = deal_hand(deck)
    hand2 = deal_hand(deck)
    winner, n1, n2 = compare_hands(hand1, hand2)
    return {
        "player1": {"name": players[0], "hand": hand1, "hand_name": n1},
        "player2": {"name": players[1], "hand": hand2, "hand_name": n2},
        "winner": winner
    }
