import random as r
from deck import DRAW
from player import PLAYER
from cpu import CPU
from dealer import DEALER
from chip import CHIP


MAX_CPUS = 4


class GAME:
    INTRO_LINES = [
        "こんにちは！",
        "ブラックジャックの会場へようこそ。",
        "全ラウンド終了時点で、最も多くのチップを集めたプレイヤーが優勝となります。",
        "冷静な判断で21に近づけ、ライバルたちをごぼう抜きしましょう。",
        "それでは、最初のベットからスタートです！",
    ]

    def __init__(self, player_name: str = "player_01", cpu_member: int = 2, max_rounds: int = 5):
        self.player_name = player_name
        self.cpu_member = min(max(cpu_member, 0), MAX_CPUS)
        self.max_rounds = max_rounds
        self.current_round = 0

        self.deck = DRAW()
        self.dealer = DEALER()
        self.player = PLAYER(self.player_name)
        self.cpus: list[CPU] = []
        self._init_cpus(self.cpu_member)

    def _init_cpus(self, count: int):
        """最大4体までCPUを生成してリストに入れる"""
        for i in range(count):
            self.cpus.append(CPU())

    def get_all_participants(self):
        """プレイヤーと全CPUをまとめて返す"""
        return [self.player] + self.cpus

    def bet(self, player_bet_amount: int):
        """プレイヤーと全CPUがチップを賭ける"""
        self.player.bet_play(player_bet_amount)
        for cpu in self.cpus:
            cpu.decide_bet()

    def deal_initial_cards(self):
        """参加者とディーラーに初期手札を2枚ずつ配る"""
        for _ in range(2):
            for member in self.get_all_participants():
                mark,value= self.deck.draw_card()
                member.mgmt.add_cards_score(mark,value)

            dealer_mark,dealer_value = self.deck.draw_card()
            self.dealer.mgmt.add_cards_score(dealer_mark,dealer_value)

    def hit_stand(self, action: str, member):
        """'hit' なら山札から1枚引いてスコア更新、'stand' なら何もしない"""
        if action == "hit":
            mark,value = self.deck.draw_card()
            return member.mgmt.add_cards_score(mark,value)
        return "stand"

    def random_turn(self):
        """ディーラー・プレイヤー・各CPUの行動順をシャッフルして返す"""
        turn = [self.dealer, self.player]
        turn.extend(self.cpus) 
        r.shuffle(turn)
        return turn

    def settle_round(self):
        """ディーラーと各参加者のスコアを比較して勝敗判定とチップ精算を行う"""
        dealer_score = self.dealer.mgmt.your_info["cards_score"]
        dealer_bust = dealer_score > 21

        for member in self.get_all_participants():
            score = member.mgmt.your_info["cards_score"]
            member_bust = score > 21

            if member_bust:
                outcome = "lose"
            elif dealer_bust:
                outcome = "win"
            elif score > dealer_score:
                outcome = "win"
            elif score < dealer_score:
                outcome = "lose"
            else:
                outcome = "draw"

            bets_amount = member.mgmt.your_info["bet_chip"]
            current_chip = member.mgmt.your_info["chip_score"]
            return_money = CHIP(current_chip).return_chip(bets_amount,outcome)
            member.mgmt.your_info["bet_chip"] = 0
            return return_money

    def next_round(self):
        """次のラウンドに向けて手札やラウンド状態をリセットする"""
        self.current_round += 1
        for member in self.get_all_participants():
            member.mgmt.your_info["cards"] = []
            member.mgmt.your_info["A"] = 0
            member.mgmt.your_info["cards_score"] = 0

        self.dealer.mgmt.your_info["cards"] = []
        self.dealer.mgmt.your_info["A"] = 0
        self.dealer.mgmt.your_info["cards_score"] = 0

    def game_ranking(self):
        """所持チップが多い順に並べてランキングを返す"""
        ranking: list[tuple[str, int]] = []
        for member in self.get_all_participants():
            name = member.mgmt.type
            chips = member.mgmt.your_info["chip_score"]
            ranking.append((name, chips))

        ranking.sort(key=lambda item: item[1], reverse=True)
        return ranking

    def is_game_over(self):
        """規定ラウンドに達したか判定"""
        return self.current_round >= self.max_rounds