#ディーラーの情報

from management import MANAGEMENT
from deck import DRAW

class DEALER:
  def __init__(self,name:str="Dealer"):
    self.name = name
    self.mgmt = MANAGEMENT("dealer")
    self.is_stand = False
  
  def reset_hand(self):
    self.mgmt.your_info["cards"] = []
    self.mgmt.your_info["A"] = 0
    self.mgmt.your_info["cards_score"] = 0

  def dealer_turn(self, deck: DRAW):
    while self.get_score() < 17:
      mark,value =deck.draw_card()
      self.mgmt.add_cards_score(mark,value)
      status = self.mgmt.is_over()
      if  status == "out":
        break

  def get_score(self):
    return self.mgmt.your_info["cards_score"]

  def get_initial_card(self,deck: DRAW):
    mark,value =deck.draw_card()
    self.mgmt.add_cards_score(mark,value)
