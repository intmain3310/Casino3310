from showdown import showdown
from js import document

def card_html(card):
    rank, suit = card[:-1], card[-1]
    color = "red" if suit in ['♥','♦'] else "black"
    return f"<div class='card {color}'>{rank}<br>{suit}</div>"

def play_game(*args, **kwargs):
    result = showdown()
    html = ""
    p1, p2 = result["player1"], result["player2"]
    html += f"<h2>{p1['name']} ({p1['hand_name']})</h2>"
    html += "".join([card_html(c) for c in p1['hand']])
    html += f"<h2>{p2['name']} ({p2['hand_name']})</h2>"
    html += "".join([card_html(c) for c in p2['hand']])
    winner_name = p1['name'] if result['winner']==0 else p2['name']
    html += f"<h2>🏆 勝者：{winner_name}</h2>"
    document.getElementById("output").innerHTML = html
