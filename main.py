# プログラムの開始・メインループ
import sys
import random as r
import pygame as py

from game import GAME

homescreen = "assets/game_background.webp"
background = "assets/homescreen.webp"
STRAT_button = "assets/START_button.webp"
setting_button = "assets/setting_button.webp"
W, H = 1920, 1200  # 起動時に実際の画面サイズで上書きする


def X(v):  # 横1920を基準にした値を、今の画面に合わせる
    return int(v * W / 1920)


def Y(v):  # 縦1200を基準にした値を、今の画面に合わせる
    return int(v * H / 1200)

CHIPS = [1, 10, 100, 1000]
WHITE, BLACK = (255, 255, 255), (0, 0, 0)


def load(name, size):
    img = py.image.load(f"assets/{name}").convert_alpha()
    return py.transform.smoothscale(img, size)


def make_setting(sc_width,sc_height,sc_center,screen,setting_text,active_input,error_message):
  blur_rect = py.Rect(sc_center[0]/2,0, sc_width // 2, sc_height)
  sub = screen.subsurface(blur_rect).copy()
  
  scale_factor = 10
  small = py.transform.smoothscale(sub,(blur_rect.width// scale_factor,blur_rect.height// scale_factor))
  blurred = py.transform.smoothscale(small,(blur_rect.width,blur_rect.height))
  
  screen.blit(blurred,blur_rect)
  py.draw.rect(screen,(0,0,0),blur_rect,2)
  
  font = py.font.SysFont("meiryo",30)
  small_font = py.font.SysFont("meiryo",20)
  
  labels = {
    "player_name":"プレイヤー名",
    "play_game":"ゲーム数"
  }
  
  input_rects = {}
  
  start_y = sc_height //4
  gap = 100
  
  for i,key in enumerate(labels):
    y = start_y + i * gap
    text = font.render(labels[key],True,(255,255,255))
    screen.blit(text,(blur_rect.x + 40,y))
    
    input_rect = py.Rect(
            blur_rect.x + 250,
            y,
            200,
            45
        )
    
    input_rects[key] = input_rect
    
    if active_input == key:
      color = (100,180,255)
    else:
      color = (255,255,255)

    py.draw.rect(screen,color,input_rect,2)
  
    value = font.render(setting_text[key],True,(255,255,255))
    
    screen.blit(
      value,
      (input_rect.x + 10,input_rect.y+5)
      )
    if error_message:
        error = small_font.render(
            error_message,
            True,
            (255, 80, 80)
        )

        screen.blit(
            error,
            (blur_rect.x + 40, sc_height * 3 // 4)
        )

  return input_rects


def handle_setting_input(event, setting_text, active_input):

    if active_input is None:
        return

    # Backspace
    if event.type == py.KEYDOWN:

        if event.key == py.K_BACKSPACE:
            setting_text[active_input] = setting_text[active_input][:-1]

    # 文字入力
    if event.type == py.TEXTINPUT:

        setting_text[active_input] += event.text


def check_setting(setting_text,settings,DEFAULT_SETTING):
  error = ""
    # プレイヤー名
  name = setting_text["player_name"]

  if not 1 <= len(name) <= 12:

        setting_text["player_name"] = DEFAULT_SETTING["player_name"]

        settings["player_name"] = DEFAULT_SETTING["player_name"]

        error = "名前は1～12文字で入力してください。"

  else:
        settings["player_name"] = name

  try:
    play_game = int(setting_text["play_game"])
    if not 1 <=play_game<=5:
      raise ValueError
    
    settings["play_game"] = play_game
  except ValueError:
    setting_text["play_game"] = str(DEFAULT_SETTING["play_game"])
    settings["play_game"] = DEFAULT_SETTING["play_game"]
    
    error = "プレイ数は1プレイ以上5プレイ以下にしてください."
    
  return error


def dealer_quote(player_name):
  intro = r.choice([
    [f"ようこそ、{player_name}さん。", "私はディーラーです。",
     "今宵はこのテーブルで、貴方様の駆け引きのお相手を務めさせていただきます。",
     "カードの巡りは気まぐれなものですが、最後に微笑むのは冷静な判断力のみ……。",
     "準備はよろしいですか？", f"では、一緒に楽しみましょう、{player_name}さん。"],
    [f"ようこそ、{player_name}さん。", "私はディーラーです。",
     "長年この卓で数多の勝負を見届けてきましたが、今夜は格別な一戦になりそうですね。",
     "さあ、チップを賭けて運命のカードを引きましょう。",
     f"そして，一緒に楽しみましょう、{player_name}さん?"],
    [f"ようこそ、{player_name}さん。", "私はディーラーです。",
     "この卓に座ったからには、運も度胸もすべて試されることになりますぞ。",
     "……もっとも、貴方様なら心配は無用でしょうがね。",
     f"では、一緒に楽しみましょう、{player_name}さん。"],
  ])
  main_quote = [
    "では次のゲームを開始しますぞ．",
    "初めにいくらのチップを賭けますかな？賭ける量を提示してくださいね.",
    "では，カードを配りますね．",
    f"{player_name}の方、カードを引きますか？引く場合，yを引かない場合はnを押してください．",
    "結果は...",
    "では私がひきますね。",
    "もう一枚引きましょうか...",
    "引き終えました．それでは結果を見ていきましょう．",
    f"私は負けました.お見事です．{player_name}さん.チップを贈答しますね.",
    f"私が勝ちました．次に期待ですぞ.{player_name}さん.",
    "引き分けですな.チップはお返ししますぞ."
    
  ]
  result_quote = [
    f"ベットできるお金が無くなってしまいましたね．これで終了としますぞ.{player_name}さん",
    f"これで試合終了です.お見事ですぞ．次のゲームも楽しみましょう!{player_name}さん"
  ]
  return [intro, main_quote, result_quote]


def bg_screen(is_started,screen):

  SCREEN_WIDTH ,SCREEN_HEIGHT = screen.get_size()

  hc = py.image.load(homescreen).convert_alpha()
  bg = py.image.load(background).convert_alpha()
  blur = py.image.load(setting_button).convert_alpha()
  start_button = py.image.load(STRAT_button).convert_alpha()

  bg_width = SCREEN_WIDTH / bg.get_width()
  bg_height = SCREEN_WIDTH / bg.get_height()

  hc_width = SCREEN_WIDTH / hc.get_width()
  hc_height = SCREEN_HEIGHT / hc.get_height()

  sb_width = SCREEN_WIDTH / (start_button.get_width() * 6)
  sb_height = SCREEN_HEIGHT / (start_button.get_height() * 6)
  
  blur_width = SCREEN_WIDTH / (blur.get_width() * 6)
  blur_height = SCREEN_HEIGHT / (blur.get_height() * 6)
  
  bg_scale = min(bg_width,bg_height)

  hc_scale = min(hc_width,hc_height)

  sb_scale = min(sb_width,sb_height)
  
  blur_scale = min(blur_width,blur_height)

  new_bg_width = int(bg.get_width() * bg_scale)
  new_bg_height = int(bg.get_height() * bg_scale)

  new_hc_width = int(hc.get_width() * hc_scale)
  new_hc_height = int(hc.get_height() * hc_scale)

  new_sb_width = int(start_button.get_width() * sb_scale)
  new_sb_height = int(start_button.get_height() * sb_scale)
  
  new_blur_width = int(blur.get_width() * blur_scale)
  new_blur_height = int(blur.get_height() * blur_scale)

  screen.fill((0, 0, 0))
  bg = py.transform.smoothscale(bg,(new_bg_width,new_bg_height))
  hc = py.transform.smoothscale(hc,(new_hc_width,new_hc_height))
  sb = py.transform.smoothscale(start_button,(new_sb_width,new_sb_height))
  blur = py.transform.smoothscale(blur,(new_blur_width,new_blur_height))

  hc_rect = hc.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
  bg_rect = bg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
  sb_rect = sb.get_rect(center = (SCREEN_WIDTH // 2 , (5 * SCREEN_HEIGHT // 8)))
  blur_rect = blur.get_rect(center = (SCREEN_WIDTH // 2 , (6 * SCREEN_HEIGHT // 8)))
  
  current_bg = bg
  current_rect = bg_rect
  
  if is_started == True:
    current_bg = hc 
    current_rect = hc_rect
  
  return current_bg,current_rect,sb,sb_rect,blur,blur_rect


class App:
    def __init__(self):
        py.init()
        py.display.set_caption("blackjack")
        global W, H
        self.screen = py.display.set_mode((0, 0), py.FULLSCREEN)
        W, H = self.screen.get_size()
        self.clock = py.time.Clock()
        self.font = py.font.SysFont("meiryo", Y(30))
        self.talk_font = py.font.SysFont("meiryo", H // 30)  # セリフの文字の大きさ
        self.table = bg_screen(True, self.screen)[:2]
        img = py.image.load("assets/blackjack_oldman.webp").convert_alpha()
        scale = min(X(380) / img.get_width(), Y(460) / img.get_height())  # 縦横比を保つ
        self.oldman = py.transform.smoothscale(img, (int(img.get_width() * scale), int(img.get_height() * scale)))
        self.talk_font = py.font.SysFont("meiryo", H // 29)
        self.bubble_rect = py.Rect(int(W * 0.18), int(H * 0.28),
                                   int(W * 0.64), int(H * 0.69))
        img = py.image.load("assets/serihu.webp").convert_alpha()
        img = img.subsurface(img.get_bounding_rect(min_alpha=20))  # 余白を切り取る
        self.bubble = py.transform.smoothscale(img, self.bubble_rect.size)
        self.bubble = load("serihu.webp", self.bubble_rect.size)
        self.back = load("back_button.png", (X(120), X(120)))
        names = ["onechip", "tenchip", "hundredchip", "thousandchip"]
        self.chips = [load(f"{n}.png", (X(110), X(110))) for n in names]
        self.game: GAME  # START後に play() で作る
        self.reset_table()

    def reset_table(self):
        self.line, self.shown = "", 0
        self.bet_text = None          # ベット入力中だけ使う
        self.active, self.error = 0, ""
        self.hint = ""

    # ---------- 描画 ----------
    def text(self, s, pos, color=WHITE):
        self.screen.blit(self.font.render(str(s), True, color), pos)

    def card(self, x, y, mark, value):
        rect = py.Rect(x, y, X(116), Y(164))
        py.draw.rect(self.screen, WHITE, rect, border_radius=8)
        py.draw.rect(self.screen, BLACK, rect, 2, border_radius=8)
        color = (200, 30, 30) if mark in "♥♦" else BLACK
        label = {1: "A", 11: "J", 12: "Q", 13: "K"}.get(value, str(value))
        self.text(label, (x + X(10), y + Y(5)), color)
        self.text(mark, (x + X(10), y + Y(50)), color)

    def draw(self):
        self.screen.fill(BLACK)
        self.screen.blit(*self.table)
        self.screen.blit(self.oldman, self.oldman.get_rect(midbottom=(X(240), H - Y(20))))
        if self.line:
            box = self.bubble_rect
            self.screen.blit(self.bubble, box)
            rows = [""]
            for ch in self.line[:int(self.shown)]:
                if self.talk_font.size(rows[-1] + ch)[0] > box.w * 0.76:
                    rows.append("")
                rows[-1] += ch
            for n, row in enumerate(rows):
                img = self.talk_font.render(row, True, WHITE)
                self.screen.blit(img, (box.x + box.w * 0.13,box.y + box.h * 0.75 + n * self.talk_font.get_linesize()))

        card_left  = 0.41   # 左端の位置
        dealer_top = 0.20   # ディーラーのカードの高さ
        player_top = 0.53   # あなたのカードの高さ
        step_x     = 0.063  # 横の間隔
        step_y     = 0.146  # 2段目までの間隔

        for who, top in ((self.game.dealer, dealer_top),(self.game.player, player_top)):
            cards = who.mgmt.your_info["cards"]
            for i, (mark, value) in enumerate(cards):
                x = int(W * (card_left + i % 6 * step_x))
                y = int(H * (top + i // 6 * step_y))
                self.card(x, y, mark, value)
            if cards:
                self.text(f"合計 {who.get_score()}",
                          (int(W * (card_left - 0.07)), int(H * (top + 0.05))))

        py.draw.rect(self.screen, (20, 20, 20), (X(1440), 0, W - X(1440), H))
        py.draw.rect(self.screen, WHITE, (X(1440), 0, W - X(1440), H), 2, border_radius=15)
        info = self.game.player.mgmt.your_info
        self.text(f"所持: {info['chip_score']}  賭け: {info['bet_chip']}", (X(1480), Y(20)))
        for i, (img, unit) in enumerate(zip(self.chips, CHIPS)):
            y = Y(80 + i * 205)
            self.screen.blit(img, (X(1625), y))
            self.text(f"{unit}チップ", (X(1480), y + Y(135)))
            if self.bet_text is not None:
                box = self.box(i)
                color = (180, 220, 255) if i == self.active else WHITE
                py.draw.rect(self.screen, color, box)
                self.text(self.bet_text[i], (box.x + X(8), box.y), BLACK)
                self.text("枚", (box.right + X(10), box.y))
        if self.bet_text is not None:
            py.draw.rect(self.screen, (60, 140, 80), self.decide(), border_radius=8)
            self.text("決定", (self.decide().x + X(45), self.decide().y + Y(8)))
            self.text(self.error, (X(1470), Y(1020)), (255, 80, 80))
        self.text(self.hint, (X(760), Y(800)))

    def box(self, i):
        return py.Rect(X(1680), Y(215 + i * 205), X(120), Y(45))

    def decide(self):
        return py.Rect(X(1665), Y(930), X(150), Y(55))

    # ---------- 共通のループ部品 ----------
    def events(self):
        self.clock.tick(60)
        events = py.event.get()
        for e in events:
            if e.type == py.QUIT or (e.type == py.KEYDOWN and e.key == py.K_ESCAPE):
                py.quit()
                sys.exit()
        return events

    def frame(self):
        events = self.events()
        self.draw()
        py.display.flip()
        return events

    def say(self, line):
        """1文字ずつ表示。クリックで全文表示→もう一度クリックで次へ"""
        self.line, self.shown = line, 0
        while True:
            self.shown = min(len(line), self.shown + 0.3)
            for e in self.frame():
                if e.type == py.MOUSEBUTTONDOWN and e.button == 1:
                    if self.shown < len(line):
                        self.shown = len(line)
                    else:
                        self.line = ""
                        return

    def wait(self, ms):
        end = py.time.get_ticks() + ms
        while py.time.get_ticks() < end:
            self.frame()

    def place_bet(self):
        self.bet_text, self.active, self.error = ["0"] * 4, 0, ""
        while True:
            for e in self.frame():
                i = self.active
                if e.type == py.MOUSEBUTTONDOWN and e.button == 1:
                    for n in range(4):
                        if self.box(n).collidepoint(e.pos):
                            self.active = n
                    if self.decide().collidepoint(e.pos):
                        counts = [int(t or 0) for t in self.bet_text]
                        total = sum(c * u for c, u in zip(counts, CHIPS))
                        have = self.game.player.mgmt.your_info["chip_score"]
                        if 1 <= total <= have:
                            for c, u in zip(counts, CHIPS):
                                self.game.bet(c, str(u))
                            self.bet_text = None
                            return
                        self.error = f"合計1～{have}で賭けてください"
                elif e.type == py.KEYDOWN and e.key == py.K_BACKSPACE:
                    self.bet_text[i] = self.bet_text[i][:-1]
                elif e.type == py.TEXTINPUT and e.text.isdecimal():
                    self.bet_text[i] = str(int(self.bet_text[i] + e.text))[:5]

    def ask_hit(self):
        self.hint = "y: 引く ／ n: 引かない"
        while True:
            for e in self.frame():
                if e.type == py.KEYDOWN and e.key in (py.K_y, py.K_n):
                    self.hint = ""
                    return e.key == py.K_y

    # ---------- ゲーム進行 ----------
    def play(self, name, rounds):
        self.game = GAME(name, rounds)
        game, player, dealer = self.game, self.game.player, self.game.dealer
        intro, talk, result = dealer_quote(name)
        for line in intro:
            self.say(line)

        while True:
            self.say(talk[0])
            self.say(talk[1])
            self.place_bet()
            self.say(talk[2])
            for _ in range(2):
                player.draw_from(game.deck)
                self.wait(600)
                dealer.get_initial_card(game.deck)
                self.wait(600)
            self.wait(1000)

            while player.get_score() < 21:
                self.say(talk[3])
                if not self.ask_hit():
                    break
                player.draw_from(game.deck)
                self.wait(800)

            if player.get_score() <= 21:      # バーストならディーラーは引かない
                self.say(talk[5])
                while dealer.get_score() < 17:
                    self.say(talk[6])
                    dealer.get_initial_card(game.deck)
                    self.wait(800)
                self.say(talk[7])
            self.say(talk[4])

            bet = player.mgmt.your_info["bet_chip"]
            money = game.settle_round()
            if money > bet:
                self.say(talk[8])         # 「私は負けました」
            elif money < bet:
                self.say(talk[9])             # 「私が勝ちました」
            else:
                self.say(talk[10])

            if player.mgmt.your_info["chip_score"] <= 0:
                self.say(result[0])
                break
            if game.current_round + 1 >= game.max_rounds:
                self.say(result[1])
                break
            game.next_round()

        self.reset_table()

    def menu(self):
        default = {"player_name": "player", "play_game": 3}
        setting = default.copy()
        texts = {k: str(v) for k, v in default.items()}
        opened, active, error, rects = False, None, "", {}
        while True:
            bg, bg_rect, start, start_rect, gear, gear_rect = bg_screen(False, self.screen) \
                if not hasattr(self, "_menu") else self._menu
            self._menu = (bg, bg_rect, start, start_rect, gear, gear_rect)
            close = self.back.get_rect(center=(W * 3 // 4, Y(80)))
            for e in self.events():
                if e.type == py.MOUSEBUTTONDOWN and e.button == 1:
                    if opened and close.collidepoint(e.pos):
                        error = check_setting(texts, setting, default)
                        opened, active = bool(error), None
                    elif opened:
                        active = next((k for k, r in rects.items()
                                       if r.collidepoint(e.pos)), None)
                    elif start_rect.collidepoint(e.pos):
                        self.play(setting["player_name"], setting["play_game"])
                    elif gear_rect.collidepoint(e.pos):
                        opened = True
                elif opened and e.type in (py.KEYDOWN, py.TEXTINPUT):
                    handle_setting_input(e, texts, active)

            self.screen.fill(BLACK)
            self.screen.blit(bg, bg_rect)
            if opened:
                rects = make_setting(W, H, (W // 2, H // 2), self.screen,
                                     texts, active, error)
                self.screen.blit(self.back, close)
            else:
                self.screen.blit(gear, gear_rect)
                self.screen.blit(start, start_rect)
            py.display.flip()


if __name__ == "__main__":
    App().menu()