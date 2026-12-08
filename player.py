# 	プレイヤーの情報

from management import MANAGEMENT
from deck import DRAW
from chip import CHIP

class PLAYER:
  def __init__(self,name,initial_chips:int = 1000):
    self.name = name
    self.chip = CHIP(initial_chips)
    self.mgmt = MANAGEMENT("player")
    self.mgmt.add_your_chip(initial_chips)
    self.is_stand = False

  def reset_hand(self): #次のグラウンドに向けて，それぞれをリセットする
    self.mgmt.your_info["cards"] = []
    self.mgmt.your_info["A"] = 0
    self.mgmt.your_info["cards_score"] = 0
    self.mgmt.your_info["bet_chip"]=0

  def bet_play(self, amount):
    self.mgmt.your_info["bet_chip"]=amount
    return self.chip.bet_game(amount)

  def draw_from(self, deck: DRAW):
    mark,value =deck.draw_card()
    return self.mgmt.add_cards_score(mark,value)

  def get_score(self) -> int:
    return self.mgmt.your_info["cards_score"]

  def get_chips(self) -> int:
    return self.chip.get_amount()
