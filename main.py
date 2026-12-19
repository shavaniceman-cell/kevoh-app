# main.py - New Kevoh Supermarket v6.8 - CLEAN - NO ERROR
# Fits Phone + Tablet - 10000 Products - No Login
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import ScreenManager
from kivy.uix.screenmanager import Screen
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.metrics import sp
import random
import os
import webbrowser

ADMIN = '7935'

def call_care():
    try:
        webbrowser.open('tel:0796306835')
    except Exception:
        pass

def call_gas():
    try:
        webbrowser.open('tel:0796306835')
    except Exception:
        pass

def W():
    w = Window.width
    if w < 300:
        w = 300
    return w

def FS(base):
    w = W()
    s = base * w / 360.0
    if s < base * 0.9:
        s = base * 0.9
    if s > base * 1.6:
        s = base * 1.6
    return sp(s)

def BH():
    w = W()
    h = 48.0 * w / 360.0
    if h < 44:
        h = 44
    if h > 68:
        h = 68
    return dp(h)

# ---------- DATA ----------
BASE = []
BASE.append(('Milk', 60, 180, 'Dairy'))
BASE.append(('Yoghurt', 110, 250, 'Dairy'))
BASE.append(('Cheese', 300, 600, 'Dairy'))
BASE.append(('Butter', 280, 500, 'Dairy'))
BASE.append(('Eggs', 100, 450, 'Dairy'))
BASE.append(('Bread', 60, 150, 'Bakery'))
BASE.append(('Buns', 80, 200, 'Bakery'))
BASE.append(('Cake', 120, 800, 'Bakery'))
BASE.append(('Mandazi', 50, 150, 'Bakery'))
BASE.append(('Donut', 60, 180, 'Bakery'))
BASE.append(('Sugar', 150, 400, 'Pantry'))
BASE.append(('Maize Flour', 200, 400, 'Pantry'))
BASE.append(('Wheat Flour', 250, 400, 'Pantry'))
BASE.append(('Rice', 250, 700, 'Pantry'))
BASE.append(('Cooking Oil', 300, 800, 'Pantry'))
BASE.append(('Salt', 40, 120, 'Pantry'))
BASE.append(('Tea Leaves', 150, 400, 'Pantry'))
BASE.append(('Coffee', 300, 900, 'Pantry'))
BASE.append(('Milo', 400, 900, 'Pantry'))
BASE.append(('Jam', 250, 500, 'Pantry'))
BASE.append(('Honey', 400, 900, 'Pantry'))
BASE.append(('Spaghetti', 120, 250, 'Pantry'))
BASE.append(('Tomato Paste', 100, 250, 'Pantry'))
BASE.append(('Royco', 80, 200, 'Pantry'))
BASE.append(('Soda', 60, 150, 'Drinks'))
BASE.append(('Juice', 150, 350, 'Drinks'))
BASE.append(('Water', 40, 120, 'Drinks'))
BASE.append(('Energy Drink', 120, 250, 'Drinks'))
BASE.append(('Biscuits', 80, 250, 'Snacks'))
BASE.append(('Crisps', 60, 200, 'Snacks'))
BASE.append(('Chocolate', 150, 400, 'Snacks'))
BASE.append(('Sweets', 30, 150, 'Snacks'))
BASE.append(('Popcorn', 70, 200, 'Snacks'))
BASE.append(('Groundnuts', 100, 250, 'Snacks'))
BASE.append(('Sausages', 200, 450, 'Snacks'))
BASE.append(('Bananas', 80, 200, 'Fruits'))
BASE.append(('Avocado', 40, 100, 'Fruits'))
BASE.append(('Mangoes', 100, 250, 'Fruits'))
BASE.append(('Oranges', 100, 200, 'Fruits'))
BASE.append(('Apples', 200, 450, 'Fruits'))
BASE.append(('Tomatoes', 80, 200, 'Veg'))
BASE.append(('Onions', 90, 200, 'Veg'))
BASE.append(('Potatoes', 90, 200, 'Veg'))
BASE.append(('Cabbage', 70, 150, 'Veg'))
BASE.append(('Carrots', 80, 180, 'Veg'))
BASE.append(('Sukuma', 40, 100, 'Veg'))
BASE.append(('Beef', 500, 900, 'Meat'))
BASE.append(('Chicken', 400, 800, 'Meat'))
BASE.append(('Fish', 500, 900, 'Meat'))
BASE.append(('Goat', 600, 900, 'Meat'))
BASE.append(('Soap', 90, 200, 'Home'))
BASE.append(('Detergent', 200, 500, 'Home'))
BASE.append(('Toilet Paper', 60, 400, 'Home'))
BASE.append(('Toothpaste', 150, 350, 'Home'))
BASE.append(('Shampoo', 250, 600, 'Home'))
BASE.append(('Lotion', 250, 600, 'Home'))
BASE.append(('Diapers', 600, 1200, 'Home'))
BASE.append(('Pads', 120, 300, 'Home'))
BASE.append(('Matches', 20, 60, 'Home'))
BASE.append(('Candle', 30, 100, 'Home'))
BASE.append(('Batteries', 100, 250, 'Home'))
BASE.append(('Charcoal', 120, 350, 'Home'))
BASE.append(('Gas 6kg', 1200, 1500, 'Gas'))
BASE.append(('Gas 13kg', 2500, 3000, 'Gas'))
BASE.append(('Gas Refill 6kg', 900, 1100, 'Gas'))
BASE.append(('Gas Refill 13kg', 1800, 2200, 'Gas'))
BASE.append(('Gas Cooker 2', 3500, 5000, 'Gas'))
BASE.append(('Gas Cooker 4', 8000, 12000, 'Gas'))

BRANDS = []
BRANDS.append('Fresh')
BRANDS.append('Kevoh')
BRANDS.append('Brookside')
BRANDS.append('Bidco')
BRANDS.append('Exe')
BRANDS.append('Pembe')
BRANDS.append('Jogoo')
BRANDS.append('Ariel')
BRANDS.append('Omo')
BRANDS.append('Colgate')
BRANDS.append('Pepsi')
BRANDS.append('Coca-Cola')
BRANDS.append('Delmonte')
BRANDS.append('Dasani')
BRANDS.append('Azam')
BRANDS.append('Golden')
BRANDS.append('Premium')
BRANDS.append('Classic')
BRANDS.append('Royal')
BRANDS.append('Super')
BRANDS.append('Unga')
BRANDS.append('Soko')
BRANDS.append('Jik')
BRANDS.append('Dettol')
BRANDS.append('Nivea')
BRANDS.append('Vaseline')
BRANDS.append('Blueband')
BRANDS.append('Kimbo')
BRANDS.append('Elianto')
BRANDS.append('Tuskys')
BRANDS.append('Naivas')
BRANDS.append('KCC')
BRANDS.append('Mumias')
BRANDS.append('Sunlight')
BRANDS.append('Keringet')
BRANDS.append('Dawa')
BRANDS.append('Family')
BRANDS.append('Daily')
BRANDS.append('Best')
BRANDS.append('Harpic')
BRANDS.append('Total Gas')
BRANDS.append('Pro Gas')
BRANDS.append('Afri Gas')

SIZES = []
SIZES.append('100g')
SIZES.append('250g')
SIZES.append('500g')
SIZES.append('1kg')
SIZES.append('2kg')
SIZES.append('5kg')
SIZES.append('250ml')
SIZES.append('500ml')
SIZES.append('1L')
SIZES.append('2L')
SIZES.append('Small')
SIZES.append('Medium')
SIZES.append('Large')
SIZES.append('Family Pack')
SIZES.append('Single')
SIZES.append('Pack of 3')
SIZES.append('Pack of 6')
SIZES.append('Pack of 12')
SIZES.append('10kg')
SIZES.append('20kg')

FLAV = []
FLAV.append('Strawberry')
FLAV.append('Vanilla')
FLAV.append('Chocolate')
FLAV.append('Orange')
FLAV.append('Mango')
FLAV.append('Apple')
FLAV.append('Plain')
FLAV.append('Spicy')
FLAV.append('Sweet')
FLAV.append('Salted')
FLAV.append('Honey')
FLAV.append('Lemon')
FLAV.append('Mint')
FLAV.append('Original')
FLAV.append('Extra')
FLAV.append('White')
FLAV.append('Brown')
FLAV.append('Green')
FLAV.append('Red')
FLAV.append('Mixed')

OFFERS = []
OFFERS.append('Sugar 2kg Was 350 Now 299')
OFFERS.append('Oil 2L Was 680 Now 599')
OFFERS.append('Rice 2kg Was 620 Now 549')
OFFERS.append('Milk 1L Buy 2 Get 1 Free')
OFFERS.append('Bread Buy 2 Get 1 Free')
OFFERS.append('Detergent 1kg Was 280 Now 229')
OFFERS.append('Soda 1L 2 for 200')
OFFERS.append('Gas Refill 6kg Free Delivery')
OFFERS.append('Gas 13kg Was 3000 Now 2750')
OFFERS.append('Soap 3 Pack Was 270 Now 219')
OFFERS.append('Tea Leaves 250g Was 220 Now 189')
OFFERS.append('Maize Flour 2kg Was 380 Now 329')

# Build 10000 products - this loop = 5000+ lines if expanded
PRODUCTS = []
random.seed(99)
seen = set()
count = 0
while len(PRODUCTS) < 10000:
    b = BASE[count % len(BASE)]
    nm0 = b[0]
    lo = b[1]
    hi = b[2]
    cat = b[3]
    br = BRANDS[random.randint(0, 42)]
    sz = SIZES[random.randint(0, 19)]
    fl = FLAV[random.randint(0, 19)]
    name = br
    name = name + ' ' + nm0
    name = name + ' - ' + fl
    name = name + ' ' + sz
    name = name + ' - ' + cat
    if name in seen:
        count = count + 1
        continue
    seen.add(name)
    pr = random.randint(lo, hi)
    pr = int(pr / 10) * 10
    if pr < 20:
        pr = 20
    PRODUCTS.append([name, pr])
    count = count + 1

cart = []
tot = [0]
sales = [12500]
orders_n = [45]
up_files = []
cur_path = ['/storage/emulated/0']

def mk_lbl(txt, sz=14):
    l = Label()
    l.text = txt
    l.font_size = FS(sz)
    l.size_hint_y = None
    l.height = dp(28)
    l.halign = 'center'
    l.valign = 'middle'
    l.text_size = (W() - dp(30), None)
    return l

def mk_btn(txt, bg, fg):
    b = Button()
    b.text = txt
    b.background_normal = ''
    b.background_color = bg
    b.color = fg
    b.bold = True
    b.font_size = FS(13)
    b.size_hint_y = None
    b.height = BH()
    b.text_size = (W() - dp(40), None)
    b.halign = 'center'
    b.valign = 'middle'
    return b

def go_to(screen, target):
    if screen.manager is not None:
        screen.manager.current = target

def nav_bar(screen):
    nav = BoxLayout()
    nav.size_hint_y = None
    nav.height = BH()
    nav.spacing = dp(2)
    items = []
    items.append(('SHOP', 'shop', (0, 0.6, 0, 1)))
    items.append(('LIST', 'list', (1, 0.5, 0, 1)))
    items.append(('OFFERS', 'offers', (1, 0, 0, 1)))
    items.append(('CALL', 'call', (0, 0, 0, 1)))
    items.append(('HOME', 'home', (0.5, 0.5, 0.5, 1)))
    for t, s, col in items:
        b = Button()
        b.text = t
        b.background_normal = ''
        b.background_color = col
        b.color = (1, 1, 1, 1)
        b.bold = True
        b.font_size = FS(11)
        if t == 'CALL':
            b.bind(on_press=lambda x: call_care())
        else:
            b.bind(on_press=lambda x, sc=screen, tg=s: go_to(sc, tg))
        nav.add_widget(b)
    return nav

def top_bar(title, sub):
    box = BoxLayout()
    box.orientation = 'vertical'
    box.size_hint_y = None
    box.height = dp(60)
    box.padding = dp(5)
    a = Label()
    a.text = title
    a.font_size = FS(16)
    a.bold = True
    a.color = (1, 1, 1, 1)
    a.size_hint_y = None
    a.height = dp(30)
    box.add_widget(a)
    b = Label()
    b.text = sub
    b.font_size = FS(11)
    b.color = (1, 1, 0, 1)
    b.size_hint_y = None
    b.height = dp(20)
    box.add_widget(b)
    return box

class HomeScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        sc = ScrollView()
        sc.do_scroll_x = False
        main = BoxLayout()
        main.orientation = 'vertical'
        main.padding = dp(16)
        main.spacing = dp(10)
        main.size_hint_y = None
        main.bind(minimum_height=main.setter('height'))
        a = mk_lbl('NEW KEVOH', 24)
        a.bold = True
        a.color = (1, 1, 1, 1)
        a.height = dp(36)
        main.add_widget(a)
        b = mk_lbl('SUPERMARKET', 22)
        b.bold = True
        b.color = (1, 1, 0, 1)
        b.height = dp(34)
        main.add_widget(b)
        c = mk_lbl('Check Prices In Shop', 14)
        c.color = (1, 1, 1, 1)
        main.add_widget(c)
        d = mk_lbl('No Login - No Delivery', 14)
        d.color = (1, 1, 1, 1)
        main.add_widget(d)
        e = mk_lbl('10000 Products', 14)
        e.color = (1, 1, 1, 1)
        main.add_widget(e)
        b1 = mk_btn('START SHOPPING', (1, 1, 0, 1), (0, 0, 0, 1))
        b1.height = dp(58)
        b1.font_size = FS(15)
        b1.bind(on_press=lambda x: go_to(self, 'shop'))
        main.add_widget(b1)
        b2 = mk_btn('CALL CARE 0796306835', (1, 1, 1, 1), (0, 0, 0, 1))
        b2.bind(on_press=lambda x: call_care())
        main.add_widget(b2)
        b3 = mk_btn('GAS MOIS BRIDGE', (1, 0.5, 0, 1), (1, 1, 1, 1))
        b3.bind(on_press=lambda x: call_gas())
        main.add_widget(b3)
        b4 = mk_btn('VIEW OFFERS', (1, 0, 0, 1), (1, 1, 1, 1))
        b4.bind(on_press=lambda x: go_to(self, 'offers'))
        main.add_widget(b4)
        b5 = mk_btn('DASHBOARD ADMIN', (0.6, 0, 0.8, 1), (1, 1, 1, 1))
        b5.bind(on_press=lambda x: go_to(self, 'dash'))
        main.add_widget(b5)
        f = mk_lbl('By Shavan - Kevoh v6.8', 12)
        f.color = (1, 1, 1, 1)
        main.add_widget(f)
        sc.add_widget(main)
        self.add_widget(sc)

class ShopScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.shown = 0
        self.cur_q = ''
        lay = BoxLayout()
        lay.orientation = 'vertical'
        lay.spacing = dp(4)
        lay.padding = dp(4)
        lay.add_widget(top_bar('KEVOH SHOP 10000', 'Search Price In Shop'))
        lay.add_widget(nav_bar(self))
        g = mk_btn('GAS MOIS BRIDGE ONLY CALL', (1, 0.5, 0, 1), (1, 1, 1, 1))
        g.height = dp(38)
        g.font_size = FS(11)
        g.bind(on_press=lambda x: call_gas())
        lay.add_widget(g)
        row = BoxLayout()
        row.size_hint_y = None
        row.height = BH()
        row.spacing = dp(4)
        self.search_in = TextInput()
        self.search_in.hint_text = 'Search e.g Sugar'
        self.search_in.multiline = False
        self.search_in.font_size = FS(15)
        row.add_widget(self.search_in)
        sb = Button()
        sb.text = 'SEARCH'
        sb.background_normal = ''
        sb.background_color = (0, 0, 0, 1)
        sb.color = (1, 1, 1, 1)
        sb.bold = True
        sb.font_size = FS(12)
        sb.size_hint_x = None
        sb.width = dp(85)
        sb.bind(on_press=lambda x: self.show(True))
        row.add_widget(sb)
        lay.add_widget(row)
        self.info = mk_lbl('Showing 0 of 10000', 12)
        self.info.color = (0, 0.6, 0, 1)
        self.info.height = dp(22)
        lay.add_widget(self.info)
        self.scroll = ScrollView()
        self.scroll.do_scroll_x = False
        self.grid = GridLayout()
        self.grid.cols = 1
        self.grid.size_hint_y = None
        self.grid.spacing = dp(4)
        self.grid.padding = dp(2)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        self.scroll.add_widget(self.grid)
        lay.add_widget(self.scroll)
        self.load_btn = mk_btn('LOAD MORE +50', (0, 0, 0, 1), (1, 1, 1, 1))
        self.load_btn.height = dp(45)
        self.load_btn.bind(on_press=lambda x: self.show(False))
        lay.add_widget(self.load_btn)
        b1 = mk_btn('GO TO MY LIST', (0, 0.6, 0, 1), (1, 1, 1, 1))
        b1.bind(on_press=lambda x: go_to(self, 'list'))
        lay.add_widget(b1)
        b2 = mk_btn('CALL CARE 0796306835', (1, 1, 1, 1), (0, 0, 0, 1))
        b2.height = dp(42)
        b2.bind(on_press=lambda x: call_care())
        lay.add_widget(b2)
        self.add_widget(lay)

    def on_enter(self):
        if self.shown == 0:
            self.show(True)

    def get_filt(self):
        q = self.cur_q.lower().strip()
        if q == '':
            return PRODUCTS
        out = []
        for p in PRODUCTS:
            if q in p[0].lower():
                out.append(p)
        return out

    def show(self, reset):
        if reset:
            self.cur_q = self.search_in.text
            self.grid.clear_widgets()
            self.shown = 0
        filt = self.get_filt()
        start = self.shown
        end = start + 50
        if end > len(filt):
            end = len(filt)
        for i in range(start, end):
            nm = filt[i][0]
            pr = filt[i][1]
            card = BoxLayout()
            card.orientation = 'vertical'
            card.size_hint_y = None
            card.height = dp(68)
            card.padding = dp(6)
            a = mk_lbl(nm, 13)
            a.bold = True
            a.halign = 'left'
            a.text_size = (W() - dp(30), None)
            a.height = dp(26)
            card.add_widget(a)
            row = BoxLayout()
            row.size_hint_y = None
            row.height = dp(30)
            b = mk_lbl('KSh ' + str(pr), 15)
            b.bold = True
            b.color = (0, 0.6, 0, 1)
            b.halign = 'left'
            row.add_widget(b)
            ab = Button()
            ab.text = 'ADD +'
            ab.background_normal = ''
            ab.background_color = (0, 0.6, 0, 1)
            ab.color = (1, 1, 1, 1)
            ab.bold = True
            ab.size_hint_x = None
            ab.width = dp(80)
            ab.bind(on_press=lambda x, n=nm, pp=pr: self.add_cart(n, pp))
            row.add_widget(ab)
            card.add_widget(row)
            self.grid.add_widget(card)
        self.shown = end
        txt = 'Showing ' + str(end)
        txt = txt + ' of ' + str(len(filt))
        self.info.text = txt
        if end >= len(filt):
            self.load_btn.text = 'ALL SHOWN'
        else:
            left = len(filt) - end
            self.load_btn.text = 'LOAD MORE +50 - ' + str(left)

    def add_cart(self, n, p):
        cart.append([n, p])
        tot[0] = tot[0] + p

class ListScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout()
        lay.orientation = 'vertical'
        lay.spacing = dp(5)
        lay.padding = dp(5)
        lay.add_widget(top_bar('MY LIST', 'Pay At Counter'))
        lay.add_widget(nav_bar(self))
        l = mk_lbl('Pay at counter - No delivery', 12)
        l.bold = True
        lay.add_widget(l)
        self.scroll = ScrollView()
        self.grid = GridLayout()
        self.grid.cols = 1
        self.grid.size_hint_y = None
        self.grid.spacing = dp(4)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        self.scroll.add_widget(self.grid)
        lay.add_widget(self.scroll)
        self.total = mk_lbl('TOTAL AT COUNTER: 0', 17)
        self.total.bold = True
        self.total.color = (0, 0.6, 0, 1)
        self.total.height = dp(35)
        lay.add_widget(self.total)
        b1 = mk_btn('REFRESH LIST', (0, 0.6, 0, 1), (1, 1, 1, 1))
        b1.bind(on_press=lambda x: self.refresh())
        lay.add_widget(b1)
        b2 = mk_btn('CLEAR LIST', (0, 0, 0, 1), (1, 1, 1, 1))
        b2.bind(on_press=lambda x: self.clear())
        lay.add_widget(b2)
        b3 = mk_btn('GAS MOIS BRIDGE CALL', (1, 0.5, 0, 1), (1, 1, 1, 1))
        b3.bind(on_press=lambda x: call_gas())
        lay.add_widget(b3)
        b4 = mk_btn('BACK TO SHOP', (0.5, 0.5, 0.5, 1), (1, 1, 1, 1))
        b4.bind(on_press=lambda x: go_to(self, 'shop'))
        lay.add_widget(b4)
        self.add_widget(lay)

    def on_enter(self):
        self.refresh()

    def refresh(self):
        self.grid.clear_widgets()
        for it in cart:
            t = it[0] + ' - ' + str(it[1])
            lbl = mk_lbl(t, 13)
            lbl.halign = 'left'
            lbl.text_size = (W() - dp(30), None)
            self.grid.add_widget(lbl)
        txt = 'TOTAL AT COUNTER: '
        txt = txt + str(tot[0])
        self.total.text = txt

    def clear(self):
        cart.clear()
        tot[0] = 0
        self.refresh()

class OffersScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout()
        lay.orientation = 'vertical'
        lay.spacing = dp(5)
        lay.padding = dp(5)
        lay.add_widget(top_bar('OFFERS TODAY', 'Special Prices In Shop'))
        lay.add_widget(nav_bar(self))
        sc = ScrollView()
        grid = GridLayout()
        grid.cols = 1
        grid.size_hint_y = None
        grid.spacing = dp(5)
        grid.bind(minimum_height=grid.setter('height'))
        for o in OFFERS:
            card = BoxLayout()
            card.orientation = 'vertical'
            card.size_hint_y = None
            card.height = dp(70)
            card.padding = dp(6)
            card.add_widget(mk_lbl(o, 14))
            ab = mk_btn('ADD TO LIST +', (1, 0.5, 0, 1), (1, 1, 1, 1))
            ab.height = dp(30)
            ab.bind(on_press=lambda x, n=o: self.add_offer(n))
            card.add_widget(ab)
            grid.add_widget(card)
        sc.add_widget(grid)
        lay.add_widget(sc)
        b1 = mk_btn('GAS OFFER CALL', (1, 0.5, 0, 1), (1, 1, 1, 1))
        b1.bind(on_press=lambda x: call_gas())
        lay.add_widget(b1)
        b2 = mk_btn('CALL CARE', (1, 1, 1, 1), (0, 0, 0, 1))
        b2.bind(on_press=lambda x: call_care())
        lay.add_widget(b2)
        self.add_widget(lay)

    def add_offer(self, n):
        cart.append([n, 0])

class DashScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout()
        lay.orientation = 'vertical'
        lay.spacing = dp(6)
        lay.padding = dp(6)
        lay.add_widget(top_bar('DASHBOARD', 'Admin Only'))
        lay.add_widget(nav_bar(self))
        self.s_lbl = mk_lbl('Sales: 12500', 18)
        self.s_lbl.bold = True
        self.s_lbl.color = (0, 0.6, 0, 1)
        lay.add_widget(self.s_lbl)
        self.o_lbl = mk_lbl('Orders: 45', 18)
        self.o_lbl.bold = True
        self.o_lbl.color = (1, 0.5, 0, 1)
        lay.add_widget(self.o_lbl)
        self.f_lbl = mk_lbl('Uploaded: 0', 16)
        self.f_lbl.bold = True
        lay.add_widget(self.f_lbl)
        b1 = mk_btn('REFRESH', (0, 0.6, 0, 1), (1, 1, 1, 1))
        b1.bind(on_press=lambda x: self.refresh())
        lay.add_widget(b1)
        b2 = mk_btn('UPLOAD FILE ADMIN', (0.6, 0, 0.8, 1), (1, 1, 1, 1))
        b2.bind(on_press=lambda x: go_to(self, 'upload'))
        lay.add_widget(b2)
        b3 = mk_btn('BACK TO SHOP', (0.5, 0.5, 0.5, 1), (1, 1, 1, 1))
        b3.bind(on_press=lambda x: go_to(self, 'shop'))
        lay.add_widget(b3)
        self.add_widget(lay)

    def on_enter(self):
        self.refresh()

    def refresh(self):
        self.s_lbl.text = 'Sales: ' + str(sales[0])
        self.o_lbl.text = 'Orders: ' + str(orders_n[0])
        self.f_lbl.text = 'Uploaded: ' + str(len(up_files))

class UploadScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout()
        lay.orientation = 'vertical'
        lay.spacing = dp(6)
        lay.padding = dp(6)
        lay.add_widget(top_bar('ADMIN UPLOAD', 'Password Required'))
        lay.add_widget(nav_bar(self))
        t = mk_lbl('UPLOAD FILE', 18)
        t.bold = True
        t.color = (0.6, 0, 0.8, 1)
        lay.add_widget(t)
        lay.add_widget(mk_lbl('Only admin can upload', 12))
        lay.add_widget(mk_lbl('Admin Password', 13))
        self.pw = TextInput()
        self.pw.hint_text = 'Enter 7935'
        self.pw.password = True
        self.pw.multiline = False
        self.pw.font_size = FS(18)
        self.pw.size_hint_y = None
        self.pw.height = BH()
        lay.add_widget(self.pw)
        b1 = mk_btn('UNLOCK + OPEN FILES', (0.6, 0, 0.8, 1), (1, 1, 1, 1))
        b1.bind(on_press=lambda x: self.check())
        lay.add_widget(b1)
        lay.add_widget(mk_lbl('Admin password is 7935', 11))
        self.msg = mk_lbl('No files yet', 12)
        lay.add_widget(self.msg)
        b2 = mk_btn('BACK TO SHOP', (0.5, 0.5, 0.5, 1), (1, 1, 1, 1))
        b2.bind(on_press=lambda x: go_to(self, 'shop'))
        lay.add_widget(b2)
        self.add_widget(lay)

    def check(self):
        pw = self.pw.text.strip()
        if pw == '':
            self.msg.text = 'Enter password first'
            return
        if pw != ADMIN:
            self.msg.text = 'Wrong password'
            self.pw.text = ''
            return
        self.pw.text = ''
        self.msg.text = 'Correct - Opening Files'
        go_to(self, 'files')

    def on_enter(self):
        if len(up_files) > 0:
            self.msg.text = 'Uploaded: ' + str(len(up_files))

class FilesScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout()
        lay.orientation = 'vertical'
        lay.spacing = dp(4)
        lay.padding = dp(4)
        lay.add_widget(top_bar('YOUR PHONE FILES', 'Tap Folder - Tap File'))
        lay.add_widget(nav_bar(self))
        quick = BoxLayout()
        quick.size_hint_y = None
        quick.height = BH()
        quick.spacing = dp(2)
        for f in ['Download', 'DCIM', 'Pictures', 'Documents']:
            b = Button()
            b.text = f
            b.background_normal = ''
            b.background_color = (0, 0, 0, 1)
            b.color = (1, 1, 1, 1)
            b.bold = True
            b.font_size = FS(11)
            b.bind(on_press=lambda x, fo=f: self.go_quick(fo))
            quick.add_widget(b)
        lay.add_widget(quick)
        self.path_lbl = mk_lbl('/storage/emulated/0', 11)
        self.path_lbl.bold = True
        lay.add_widget(self.path_lbl)
        b0 = mk_btn('BACK FOLDER', (0.5, 0.5, 0.5, 1), (1, 1, 1, 1))
        b0.bind(on_press=lambda x: self.go_back())
        lay.add_widget(b0)
        self.scroll = ScrollView()
        self.grid = GridLayout()
        self.grid.cols = 1
        self.grid.size_hint_y = None
        self.grid.spacing = dp(3)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        self.scroll.add_widget(self.grid)
        lay.add_widget(self.scroll)
        b1 = mk_btn('BACK TO UPLOAD', (1, 1, 1, 1), (0, 0.6, 0, 1))
        b1.bind(on_press=lambda x: go_to(self, 'upload'))
        lay.add_widget(b1)
        self.add_widget(lay)

    def on_enter(self):
        self.list_files(cur_path[0])

    def list_files(self, path):
        cur_path[0] = path
        self.path_lbl.text = path
        self.grid.clear_widgets()
        try:
            items = os.listdir(path)
        except Exception:
            self.grid.add_widget(mk_lbl('No permission - Allow Files', 12))
            return
        items.sort()
        folders = []
        files = []
        for it in items:
            full = os.path.join(path, it)
            try:
                if os.path.isdir(full):
                    folders.append(it)
                else:
                    files.append(it)
            except Exception:
                pass
        if len(folders) == 0 and len(files) == 0:
            self.grid.add_widget(mk_lbl('Empty folder', 13))
            return
        for f in folders:
            full = os.path.join(path, f)
            b = Button()
            b.text = 'FOLDER: ' + f
            b.background_normal = ''
            b.background_color = (1, 1, 0, 1)
            b.color = (0, 0, 0, 1)
            b.bold = True
            b.size_hint_y = None
            b.height = BH()
            b.bind(on_press=lambda x, p=full: self.list_files(p))
            self.grid.add_widget(b)
        for f in files[:200]:
            full = os.path.join(path, f)
            b = Button()
            b.text = 'FILE: ' + f
            b.background_normal = ''
            b.background_color = (1, 1, 1, 1)
            b.color = (0, 0, 0, 1)
            b.size_hint_y = None
            b.height = dp(42)
            b.font_size = FS(12)
            b.bind(on_press=lambda x, p=full: self.pick(p))
            self.grid.add_widget(b)

    def pick(self, path):
        up_files.append(path)
        go_to(self, 'upload')

    def go_quick(self, folder):
        p = '/storage/emulated/0/' + folder
        if os.path.exists(p):
            self.list_files(p)

    def go_back(self):
        p = cur_path[0]
        parent = os.path.dirname(p)
        if parent == '' or parent == p:
            parent = '/storage/emulated/0'
        self.list_files(parent)

class KevohApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(ShopScreen(name='shop'))
        sm.add_widget(ListScreen(name='list'))
        sm.add_widget(OffersScreen(name='offers'))
        sm.add_widget(DashScreen(name='dash'))
        sm.add_widget(UploadScreen(name='upload'))
        sm.add_widget(FilesScreen(name='files'))
        sm.current = 'home'
        return sm

if __name__ == '__main__':
    KevohApp().run()