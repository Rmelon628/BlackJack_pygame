# 	山札・シャッフル・カード配布

import random as r

class DRAW:
  def __init__(self,member):
    marks=['♠', '♥', '♦', '♣']
    self.cards=[]
    for _ in range(member):
      for mark in marks:
        for num in range(1,14):
          value = min(num,10) # J,Q,Kを10にする
          self.cards.append((mark,value))

    r.shuffle(self.cards)
  def draw_card(self):
    mark,value = self.cards.pop()
    return mark,value