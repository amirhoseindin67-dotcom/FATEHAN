import secrets
import string
import re
import string
import re
import hashlib
import hmac

# -*- coding: utf-8 -*-
import json
import os
import time
import random
from datetime import datetime, timezone, timedelta
import urllib.request
import urllib.parse

TOKEN = os.getenv("BALE_BOT_TOKEN", "").strip()
if not TOKEN:
    raise RuntimeError("BALE_BOT_TOKEN is not configured")
ADMIN_ID = "387912697"
ADMIN_USERNAME = "@amir_eaea"
DB_FILE = "/app/data/fatehan_data.json"
BASE = "https://tapi.bale.ai/bot" + TOKEN.strip() + "/"

ECONOMY = {
    "کارخانه رب‌سازی": (5000, 700),
    "کارخانه تولید خودرو": (6000, 1000),
    "کارخانه فولاد": (7000, 1500),
    "تولیدی لباس": (5000, 2500),
    "کارخانه فضاپیما": (10000, 5000),
    "پاساژ تجاری": (4000, 300),
    "پالایشگاه نفت": (1000, 500),
}

INFRA = {
    "فرودگاه غیرنظامی": (1000, 0),
    "راه‌آهن": (300, 0),
    "پتروشیمی": (500, 0),
    "معدن الماس": (750, 0),
    "معدن طلا": (500, 0),
    "معدن نقره": (300, 0),
    "معدن برنز": (250, 0),
    "بیمارستان": (800, 50),
    "داروخانه": (300, 3),
    "انبار نفت": (500, 0),
}

# تجهیزات قدیمی از فروشگاه حذف شدند.
# موجودی ذخیره‌شده بازیکنان دست‌نخورده باقی می‌ماند.
VIP_STORE = {
    "بمب ویلدا": 40000,
    "بمب فیلتلا": 34000,
    "بمب روسن": 23000,
    "بمب جیانگ": 28000,
    "بمب دیان": 10000,
    "بمب للواس": 190000,
    "بمب دوراس": 1000,
}

EQUIPMENT_CATEGORIES = {
    "پدافندی": {
        "سامانه باور": 400,
        "سامانه پاتریوت": 400,
        "سامانه خرداد": 300,
        "سامانه ضد هک": 600,
        "سامانه مرصاد": 900,
        "سامانه تاد": 1100,
    },
    "موشکی": {
        "موشک سجیل": 70,
        "موشک شهاب": 80,
        "موشک عماد": 50,
        "موشک خرمشهر": 90,
        "موشک فاتح": 100,
        "موشک خیبرشکن": 90,
        "موشک آوانگارد": 100,
        "موشک هرمز": 600,
        "موشک ضد کشتی": 140,
        "موشک با کلاهک هسته‌ای": 6000,
        "موشک آر اس 28": 500,
        "موشک دانگ فنگ 14": 700,
        "موشک ترادینت 2": 500,
    },
    "فرودگاه": {
        "جنگنده F-47": 40,
        "جنگنده f_35": 70,
        "جنگنده A_10": 30,
        "جنگنده f_15": 80,
        "جنگنده f_4": 10,
        "جنگنده تایفون": 90,
        "جنگنده تایفون_13": 40,
        "جنگنده تایفون_22": 66,
        "جنگنده صاعقه": 59,
        "جنگنده سوخو-۷۰": 100,
        "جنگنده سوخو-۳۵": 40,
        "جنگنده میگ_119": 27,
        "جنگنده میگ_70": 44,
        "جنگنده میگ_13": 90,
        "جنگنده f_16": 40,
        "بمب افکن B2": 1100,
        "بمب افکن B52": 4000,
        "بمب افکن ویژه فاتحان": 7000,
        "بمب افکن بوئینگ_11": 1900,
        "بمب افکن سافون‌_16": 7000,
    },
    "پایگاه زرهی": {
        "تانک ذوالفقار": 40,
        "تانک مرکاوا": 70,
        "تانک سیمرغ": 20,
        "تانک پلنگ سیاه": 700,
        "تانک mbt_20": 90,
        "تانک پانتر": 56,
        "تانک t_14": 68,
        "تانک لئوپارد": 39,
        "نفربر 10 نفره": 80,
        "نفربر 20 نفره": 90,
        "نفربر 30 نفره": 100,
        "نفربر 40 نفره": 110,
        "نفربر 50 نفره": 120,
        "نفربر 60 نفره": 130,
        "نفربر 70 نفره": 140,
        "نفربر 80 نفره": 150,
        "نفربر 90 نفره": 160,
        "نفربر 100 نفره": 170,
    },
    "پهپادی": {
        "پهپاد شاهد": 60,
        "پهپاد آرش": 70,
        "پهپاد MQ9": 100,
        "پهپاد هیمرس": 110,
        "پهپاد حدید": 150,
        "پهپاد شناسایی سیمرغ": 170,
        "پهپاد MQ8": 90,
        "پهپاد لوکزامبورگ": 210,
        "پهپاد وینگ لونگ": 180,
        "پهپاد اوخوتنیک": 90,
        "پهپاد tb2": 40,
        "پهپاد free": 70,
    },
    "کشتیرانی": {
        "ناوشکن دنا": 1100,
        "ناو پهپادبر سلیمانی": 780,
        "ناو هواپیمابر آبرامز نیلکن": 680,
        "ناو هواپیمابر جرالدفورد": 2000,
        "ناو کلاس نیمیتز": 3000,
        "ناو کوئین الیزابت": 4000,
        "زیردریایی ویرجینیا کلاس": 3000,
        "زیردریایی استیوت": 2500,
        "نفتکش با قابلیت حمل 2 میلیون بشکه نفت": 700,
        "نفتکش با قابلیت حمل 5 میلیون بشکه نفت": 1000,
        "قایق تندرو فاتح": 20,
        "قایق تندرو کلاس همینا": 40,
        "قایق تندرو والد": 60,
        "کشتی تجاری": 10,
    },
}

EQUIPMENT_EMOJIS = {
    "پدافندی": "🛡️",
    "موشکی": "🚀",
    "فرودگاه": "✈️",
    "پایگاه زرهی": "🏰",
    "پهپادی": "🛩️",
    "کشتیرانی": "🚢",
}

REQUIRED_BUILDINGS = {
    "پدافندی": "مرکز دفاعی",
    "موشکی": "مرکز پشتیبانی",
    "فرودگاه": "مرکز هوایی",
    "پایگاه زرهی": "مرکز زمینی",
    "پهپادی": "مرکز شناسایی",
    "کشتیرانی": "مرکز دریایی",
}

EQUIPMENT = {
    name: (price, 0)
    for category in EQUIPMENT_CATEGORIES.values()
    for name, price in category.items()
}

MILITARY_BUILDINGS = {
    "مرکز هوایی": (5000, 0),
    "مرکز زمینی": (3000, 0),
    "مرکز دریایی": (2000, 0),
    "مرکز دفاعی": (900, 0),
    "مرکز شناسایی": (1500, 0),
    "مرکز پشتیبانی": (5000, 0),
}

TECHNOLOGIES = {
    "پزشکی هسته‌ای": ("happiness", 8),
    "داروسازی پیشرفته": ("happiness", 7),
    "کشاورزی هوشمند": ("happiness", 5),
    "انرژی خورشیدی": ("income", 5),
    "انرژی بادی": ("income", 5),
    "رباتیک صنعتی": ("income", 5),
    "هوش مصنوعی": ("income", 5),
    "آموزش دیجیتال": ("happiness", 6),
    "حمل‌ونقل هوشمند": ("happiness", 4),
    "تصفیه آب": ("happiness", 7),
    "بازیافت پیشرفته": ("happiness", 4),
    "زیست‌فناوری": ("happiness", 6),
    "ارتباطات نسل جدید": ("income", 5),
    "ساخت‌وساز نوین": ("happiness", 5),
    "مواد پیشرفته": ("income", 5),
    "مدیریت هوشمند شهر": ("happiness", 6),
    "فناوری نظامی ویژه": ("special", 0),
}

TECH_COST = 600
TECH_TIME = 25 * 60 * 60

DEFAULT_DB = {
    "players": {},
    "alliances": {},
    "gift_codes": {},
    "special_enabled": False,
    "next_alliance": 1,
}


def load_db():
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)

    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_DB, f, ensure_ascii=False, indent=2)

    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            db = json.load(f)

        if not isinstance(db, dict):
            raise ValueError("DATABASE FORMAT IS INVALID")

        if not isinstance(db.get("players"), dict):
            raise ValueError("PLAYERS DATA IS INVALID")

        for k, v in DEFAULT_DB.items():
            if k not in db:
                db[k] = json.loads(json.dumps(v))

        return db

    except Exception as e:
        raise RuntimeError(
            "DATABASE READ FAILED: " + DB_FILE
        ) from e

DB = load_db()
DB.setdefault("transfer_requests", {})
DB.setdefault("next_transfer_id", 1)

def save():
    temp = DB_FILE + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        json.dump(DB, f, ensure_ascii=False, indent=2)
    os.replace(temp, DB_FILE)

def api(method, data=None, params=None):
    url = BASE + method
    if params:
        url += "?" + urllib.parse.urlencode(params)
    body = None
    headers = {}
    if data is not None:
        body = json.dumps(data, ensure_ascii=False).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=45) as r:
        result = json.loads(r.read().decode())
    if not result.get("ok"):
        raise RuntimeError(result)
    return result.get("result")

def send(chat, text, kb=None):
    data = {"chat_id": chat, "text": text}
    if kb:
        data["reply_markup"] = {"inline_keyboard": kb}
    return api("sendMessage", data)

def answer(cb, text=""):
    try:
        api("answerCallbackQuery", {
            "callback_query_id": cb,
            "text": text
        })
    except Exception as e:
        print("Callback error:", e)

def b(text, data):
    return {"text": text, "callback_data": data}

def player(uid):
    return DB["players"].get(str(uid))  

def admin(uid):
    return str(uid) == ADMIN_ID

def new_player(uid, country):
    country = country.strip()
    if len(country) < 2 or len(country) > 32:
        return False
    for p in DB["players"].values():
        if p.get("country", "").casefold() == country.casefold():
            return False
    DB["players"][str(uid)] = {
        "country": country,
        "coins": 70000,
        "happiness": 50,
        "level": 1,
        "buildings": {},
        "infra": {},
        "equipment": {},
        "technologies": {},
        "research": {},
        "military_upgrade": False,
        "last_income": int(time.time()),
        "last_statement": 0,
        "last_battle": 0,
        "last_wheel": 0,
        "alliance": None,
        "state": None,
        "used_gifts": [],
        "requests": [],
    }
    save()
    return True

def daily_income(p):
    total = sum(
        ECONOMY[n][1] * count
        for n, count in p["buildings"].items()
        if n in ECONOMY
    )
    bonus = sum(
        5 for name in p["technologies"]
        if TECHNOLOGIES.get(name, ("", 0))[0] == "income"
    )
    return int(total * (1 + bonus / 100))

def collect_income(p):
    now = int(time.time())
    last = int(p["last_income"])
    days = (now - last) // 86400
    if days <= 0:
        return 0
    amount = daily_income(p) * days
    p["coins"] += amount
    p["last_income"] += days * 86400
    save()
    return amount

def finish_research(p):
    now = int(time.time())
    completed = []
    for name, started in list(p["research"].items()):
        if now - int(started) >= TECH_TIME:
            del p["research"][name]
            p["technologies"][name] = True
            kind, bonus = TECHNOLOGIES[name]
            if kind == "happiness":
                p["happiness"] = min(100, p["happiness"] + bonus)
            completed.append(name)
    if completed:
        save()
    return completed

def start_research(p, name):
    finish_research(p)
    if name not in TECHNOLOGIES:
        return "فناوری پیدا نشد."
    if name in p["technologies"] or name in p["research"]:
        return "این فناوری قبلاً شروع شده یا تکمیل شده است."
    if name == "فناوری نظامی ویژه":
        return "این فناوری با هماهنگی مدیر و هزینه ۵۰ هزار تومان فعال می‌شود."
    if p["coins"] < TECH_COST:
        return "برای تحقیق ۶۰۰ سکه لازم داری."
    p["coins"] -= TECH_COST
    p["research"][name] = int(time.time())
    save()
    return "تحقیق «" + name + "» شروع شد. زمان تکمیل: ۲۵ ساعت."

def country_info(p):
    lines = [
        "🌍 مشخصات کشور",
        "نام: " + p["country"],
        "آیدی عددی: " + str(next(
            (uid for uid, x in DB["players"].items() if x is p), ""
        )),
        "💰 سکه: " + str(p.get("coins", 0)),
        "📈 درآمد روزانه: " + str(daily_income(p)),
        "😊 رضایت مردمی: " + str(p.get("happiness", 50)) + "%",
        "⭐ سطح: " + str(p.get("level", 1)),
        "",
        "🏭 کارخانه‌ها:",
    ]

    lines += [
        f"• {n}: {c}"
        for n, c in p.get("buildings", {}).items()
    ] or ["• ندارد"]

    lines += ["", "🏗 زیرساخت‌ها:"]
    lines += [
        f"• {n}: {c}"
        for n, c in p.get("infra", {}).items()
    ] or ["• ندارد"]

    lines += ["", "🏰 ساختمان‌های نظامی:"]
    lines += [
        f"• {n}: {c}"
        for n, c in p.get("military_buildings", {}).items()
    ] or ["• ندارد"]

    lines += ["", "🎒 تجهیزات عادی خریداری‌شده:"]
    equipment = p.get("equipment", {})
    lines += [
        f"• {name}: {count} عدد"
        for name, count in equipment.items()
        if count
    ] or ["• هنوز تجهیزاتی خریداری نشده است."]

    lines += ["", "✨ تجهیزات ویژه VIP:"]
    vip = p.get("vip_equipment", {})
    active_vip = [
        name for name, enabled in vip.items()
        if enabled
    ]
    lines += [
        f"• {name}: ✅ فعال"
        for name in active_vip
    ] or ["• تجهیزات VIP فعالی وجود ندارد."]

    lines += ["", "🧪 فناوری‌ها:"]
    lines += [
        "• " + n
        for n in p.get("technologies", [])
    ] or ["• ندارد"]

    lines += ["", "🔬 تحقیقات در حال انجام:"]
    for n, started in p.get("research", {}).items():
        left = max(
            0,
            TECH_TIME - (int(time.time()) - int(started))
        )
        lines.append(
            f"• {n}: {left // 3600} ساعت و {(left % 3600) // 60} دقیقه"
        )

    return "\\n".join(lines)

def main_menu(uid=None):
    rows = [
        [b("🌍 کشور من", "country"), b("⚔️ حمله", "battle")],
        [b("💰 اقتصاد", "economy"), b("🏗 زیرساخت", "infra")],
        [b("🏰 ساختمان‌های نظامی", "military_buildings")],
        [b("🔄 انتقال دارایی", "transfer")],
        [b("🎒 تجهیزات", "equipment"), b("🧪 فناوری", "technology")],
        [b("📣 بیانیه", "statement"), b("🤝 اتحادها", "alliances")],
        [b("🎡 گردونه شانس", "wheel"), b("🧩 معمای ریاضی", "math")],
        [b("✊ سنگ کاغذ قیچی", "rps"), b("🎁 کد هدیه", "gift")],
        [b("✨ تجهیزات ویژه", "special"), b("📜 قوانین", "rules")],
    ]

    if admin(uid):
        rows.append([b("🛠 مدیریت", "admin")])

    return rows

def home(chat, text="🏰 جنگ جهانی فاتحان"):
    send(chat, text, main_menu(chat))

def list_countries(chat, prefix):
    rows = [
        [b(p["country"], prefix + uid)]
        for uid, p in DB["players"].items()
    ]
    if not rows:
        rows = [[b("کشوری ثبت نشده", "noop")]]
    rows.append([b("⬅️ بازگشت", "home")])
    send(chat, "یک کشور را انتخاب کن:", rows)

def buy(p, category, name):
    catalogs = {
        "eco": ECONOMY,
        "infra": INFRA,
        "equip": EQUIPMENT,
        "military": MILITARY_BUILDINGS,
    }

    keys = {
        "eco": "buildings",
        "infra": "infra",
        "equip": "equipment",
        "military": "military_buildings",
    }

    catalog = catalogs.get(category)
    key = keys.get(category)

    if catalog is None or name not in catalog:
        return "مورد پیدا نشد."

    # بررسی ساختمان موردنیاز تجهیزات عادی
    if category == "equip":
        required_category = None

        for category, items in EQUIPMENT_CATEGORIES.items():
            if name in items:
                required_category = category
                break

        if required_category is None:
            return "دسته تجهیزات پیدا نشد."

        required_building = REQUIRED_BUILDINGS[required_category]

        if p.get("military_buildings", {}).get(required_building, 0) < 1:
            return "ابتدا ساختمان «" + required_building + "» را بساز."

    price, bonus = catalog[name]

    if p.get("coins", 0) < price:
        return "سکه کافی نداری."

    p["coins"] -= price
    p.setdefault(key, {})
    p[key][name] = p[key].get(name, 0) + 1

    if category == "infra":
        p["happiness"] = min(
            100,
            p.get("happiness", 50) + bonus
        )

    save()
    return (
        "✅ " + name + " خریداری شد.\n"
        "📦 تعداد موجود: " + str(p[key][name]) + "\n"
        "💰 هزینه: " + format(price, ",") + " سکه"
    )


def show_technology(chat, p):
    rows = []
    for name in TECHNOLOGIES:
        if name in p["technologies"]:
            label, data = "✅ " + name, "noop"
        elif name in p["research"]:
            label, data = "⏳ " + name, "noop"
        else:
            label, data = name + " | ۶۰۰ سکه", "tech:" + name
        rows.append([b(label, data)])
    rows.append([b("بررسی تحقیقات", "techcheck")])
    rows.append([b("⬅️ منوی اصلی", "home")])
    send(chat, "🧪 فناوری کشور\nهزینه تحقیق: ۶۰۰ سکه\nزمان تحقیق: ۲۵ ساعت", rows)



ADMIN_PASSWORD_HASH = "d7fb875b5ae121e6a2d7bc97b43ccb48a4d0b9ff310434711f16890227c51795"
ADMIN_LOGIN_PENDING = set()
ADMIN_SESSIONS = set()

def send_admin_panel(chat):
    send(chat, "🛠 پنل مدیریت", [
        [b("📊 آمار بازی", "admin_stats")],
        [b("💰 افزایش سکه", "admin_money")],
        [b("📢 پیام همگانی", "admin_broadcast")],
        [b("🎁 ساخت کد هدیه", "admin_gift")],
        [b("✨ مدیریت فروشگاه VIP", "admin_vip")],
        [b("🔒 خروج از پنل", "admin_logout")],
        [b("⬅️ بازگشت", "home")]
    ])



# ================= سیستم بازی‌های روزانه =================

GAME_CHANNEL = "@akhbar_world_war_fatehan"
TEHRAN_TZ = timezone(timedelta(hours=3, minutes=30))

def fatehan_now():
    return datetime.now(TEHRAN_TZ)

def fatehan_digits(value):
    return str(value).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))

def fatehan_daily_games(p):
    today = fatehan_now().strftime("%Y-%m-%d")
    state = p.get("daily_games", {})
    if state.get("date") != today:
        state = {
            "date": today,
            "math": 0,
            "rps": 0,
            "wheel": 0
        }
        p["daily_games"] = state
        save()
    return state

def fatehan_penalty(p, amount=250):
    coins = max(0, int(p.get("coins", 0)))
    deducted = min(coins, amount)
    p["coins"] = coins - deducted
    return deducted

def fatehan_expire_math(uid, chat, token):
    p = player(uid)
    if not p:
        return
    pending = p.get("math_pending")
    if not pending or pending.get("token") != token:
        return
    if time.time() < pending.get("expires", 0):
        return

    p.pop("math_pending", None)
    deducted = fatehan_penalty(p)
    save()
    send(
        chat,
        "⏰ زمان معما تمام شد!\n"
        "پاسخ ثبت نشد.\n"
        "💸 جریمه: " + str(deducted) + " سکه"
    )

def fatehan_spin_wheel(p, chat):
    prizes = [
        ("۱۰۰ سکه", 100, "coins"),
        ("۳۰۰ سکه", 300, "coins"),
        ("۵۰۰ سکه", 500, "coins"),
        ("۷۸۰ سکه", 780, "coins"),
        ("۹۰۰ سکه", 900, "coins"),
        ("۱۱۰۰ سکه", 1100, "coins"),
        ("۵۰۰۰ سکه", 5000, "coins"),
        ("بمب جیانگ", 1, "jiang")
    ]

    # هفت جایزه سکه‌ای وزن برابر؛ بمب ۲۵ درصد وزن کمتر
    prize = random.choices(
        prizes,
        weights=[100, 100, 100, 100, 100, 100, 100, 75],
        k=1
    )[0]

    name, amount, kind = prize
    if kind == "coins":
        p["coins"] = int(p.get("coins", 0)) + amount
        result = "🪙 جایزه تو: " + name
    else:
        current = vip_count(p, "بمب جیانگ")
        set_vip_count(p, "بمب جیانگ", current + 1)
        result = "💣 تبریک! یک عدد بمب جیانگ به تجهیزات VIP کشورت اضافه شد."

    state = fatehan_daily_games(p)
    state["wheel"] = int(state.get("wheel", 0)) + 1
    p["last_wheel"] = int(time.time())
    save()

    send(
        chat,
        "🎡 نتیجه گردونه شانس\n\n"
        "🎉 " + result + "\n\n"
        "🎟 تعداد استفاده امروز: " + str(state["wheel"]) + " از ۲"
    )

# ================= پایان توابع بازی =================


def process_message(msg):
    chat_info = msg.get("chat", {})
    chat = chat_info.get("id")
    chat_type = chat_info.get("type", "")

    # پیام کانال و گروه نباید وارد بازی شود.
    if chat_type != "private":
        return

    uid = str(msg.get("from", {}).get("id", ""))
    text = (msg.get("text") or "").strip()

    if not chat or not uid:
        return

    p = player(uid)

    if uid in ADMIN_LOGIN_PENDING:
        ADMIN_LOGIN_PENDING.discard(uid)

        if not admin(uid):
            send(chat, "⛔ دسترسی غیرمجاز.")
            return

        entered_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()

        if hmac.compare_digest(entered_hash, ADMIN_PASSWORD_HASH):
            ADMIN_SESSIONS.add(uid)
            send(chat, "✅ ورود موفق بود.")
            send_admin_panel(chat)
        else:
            send(chat, "❌ رمز اشتباه است. دوباره دستور /admin را بفرست.")

        return



    # پاسخ معمای ریاضی
    if p and p.get("math_pending"):
        pending = p["math_pending"]
        p.pop("math_pending", None)

        if time.time() > pending.get("expires", 0):
            deducted = fatehan_penalty(p)
            save()
            send(chat, "⏰ زمان معما تمام شده بود.\n💸 جریمه: " + str(deducted) + " سکه")
            return

        if not text.lstrip("-").isdigit():
            p["math_pending"] = pending
            save()
            send(chat, "لطفاً پاسخ را فقط به‌صورت عدد بفرست.")
            return

        answer_value = int(text)
        if answer_value == pending["answer"]:
            p["coins"] = int(p.get("coins", 0)) + 500
            save()
            send(chat, "✅ پاسخ درست بود!\n🪙 ۵۰۰ سکه جایزه گرفتی.")
        else:
            deducted = fatehan_penalty(p)
            save()
            send(chat, "❌ پاسخ اشتباه بود.\n💸 جریمه: " + str(deducted) + " سکه")
        return

    # انتشار بیانیه در کانال
    if p and p.get("statement_pending"):
        last = int(p.get("last_statement", 0))
        remaining = 120 - (int(time.time()) - last)
        if remaining > 0:
            p.pop("statement_pending", None)
            save()
            send(chat, "⏳ برای بیانیه بعدی " + str(remaining) + " ثانیه صبر کن.")
            return

        statement_text = text.strip()
        if len(statement_text) < 2:
            send(chat, "متن بیانیه خیلی کوتاه است؛ متن کامل‌تری بفرست.")
            return

        now = fatehan_now()
        timestamp = fatehan_digits(now.strftime("%Y/%m/%d - %H:%M"))
        country = str(p.get("country", "نامشخص"))

        announcement = (
            "🗺 کشور صادر کننده: " + country + "\n"
            "🕰 ساعت و تاریخ صدور: " + timestamp + "\n"
            "________________________\n"
            + statement_text
        )

        try:
            send(GAME_CHANNEL, announcement)
        except Exception as e:
            print("Statement channel error:", repr(e))
            send(
                chat,
                "❌ ارسال بیانیه به کانال ناموفق بود.\n"
                "مطمئن شو ربات در کانال مدیر است و اجازه ارسال پیام دارد."
            )
            return

        p.pop("statement_pending", None)
        p["last_statement"] = int(time.time())
        save()
        send(chat, "✅ بیانیه کشور تو با موفقیت در کانال منتشر شد.")
        return


    # شروع ثبت‌نام
    if text == "/start":
        if p and p.get("country"):
            home(chat)
            return

        if p is None:
            DB["players"][uid] = {"state": "register_country"}
        else:
            p["state"] = "register_country"
        save()
        send(chat, "🏰 به جنگ جهانی فاتحان خوش آمدی!\n\nنام کشور خودت را ارسال کن:")
        return

    # ادامه ثبت‌نام
    if p and p.get("state") == "register_country":
        if len(text) < 2 or len(text) > 32:
            send(chat, "نام کشور باید بین ۲ تا ۳۲ حرف باشد.")
            return

        if new_player(uid, text):
            send(chat, "🎉 کشور تو با موفقیت ساخته شد!")
            home(chat)
        else:
            send(chat, "این نام کشور تکراری یا نامعتبر است. نام دیگری بفرست.")
        return

    # کاربر ثبت‌نام‌نشده
    if not p or not p.get("country"):
        send(chat, "برای شروع بازی دستور /start را بفرست.")
        return

    # دریافت درآمد

    # دریافت تعداد تجهیزات برای حمله
    if p.get("attack_pending"):
        if not text.isdigit() or int(text) < 1:
            send(chat, "لطفاً تعداد را به‌صورت عدد مثبت بفرست.")
            return

        pending = p.pop("attack_pending")
        amount = int(text)
        name = pending["name"]
        available = (
            vip_count(p, name) if pending["vip"]
            else int(p.get("equipment", {}).get(name, 0) or 0)
        )

        if amount > available:
            p["attack_pending"] = pending
            save()
            send(chat, "موجودی کافی نیست. موجودی فعلی: " + str(available))
            return

        state = p.get("attack_state", {})
        state.setdefault("selected", {})
        state["selected"][name] = state["selected"].get(name, 0) + amount
        p["attack_state"] = state
        save()
        attack_show_categories(chat, uid)
        return


    # سیستم انتقال دارایی
    if p.get("transfer_pending"):
        pending = p.pop("transfer_pending")
        if not text.isdigit() or int(text) < 1:
            p["transfer_pending"] = pending
            save()
            send(chat, "لطفاً یک عدد مثبت وارد کن.")
            return

        amount = int(text)
        target_uid = str(pending.get("target", ""))
        target = DB.get("players", {}).get(target_uid)
        kind = pending.get("kind")
        name = pending.get("name")

        if not target or target_uid == uid:
            save()
            send(chat, "کشور مقصد معتبر نیست.")
            return

        if kind == "coins":
            available = int(p.get("coins", 0))
        elif kind == "equip":
            available = int(p.get("equipment", {}).get(name, 0) or 0)
        elif kind == "vip":
            available = vip_count(p, name)
        else:
            save()
            send(chat, "نوع دارایی معتبر نیست.")
            return

        if amount > available:
            p["transfer_pending"] = pending
            save()
            send(chat, "موجودی کافی نیست. موجودی فعلی: " + str(available))
            return

        # کسر دارایی تا زمان تصمیم کشور مقصد
        if kind == "coins":
            p["coins"] = available - amount
        elif kind == "equip":
            p["equipment"][name] = available - amount
        else:
            set_vip_count(p, name, available - amount)

        request_id = str(DB.get("next_transfer_id", 1))
        DB["next_transfer_id"] = int(request_id) + 1

        DB.setdefault("transfer_requests", {})[request_id] = {
            "sender": uid,
            "target": target_uid,
            "sender_country": p.get("country", "نامشخص"),
            "kind": kind,
            "name": name,
            "amount": amount,
            "status": "pending",
            "created_at": int(time.time())
        }

        save()

        asset_name = (
            "سکه" if kind == "coins"
            else name
        )

        send(
            target_uid,
            "📩 درخواست انتقال دارایی\n\n"
            "🌍 فرستنده: " + str(p.get("country", "نامشخص")) +
            "\n🎁 دارایی: " + str(asset_name) +
            "\n🔢 تعداد: " + str(amount) +
            "\n\nآیا انتقال را قبول می‌کنی؟",
            [[
                b("✅ قبول انتقال", "tr_accept:" + request_id),
                b("❌ رد انتقال", "tr_reject:" + request_id)
            ]]
        )

        send(chat, "✅ درخواست انتقال برای کشور مقصد ارسال شد.\n"
                   "دارایی تا زمان پاسخ مقصد نزد سیستم محفوظ است.")
        return

    # ارسال پیام دیپلماتیک
    if p.get("diplomacy_pending"):
        target_uid = str(p.pop("diplomacy_pending"))
        target = DB.get("players", {}).get(target_uid)
        save()
        if target:
            send(target_uid, "💬 پیام دیپلماتیک از کشور " +
                 str(p.get("country", "نامشخص")) + ":\n\n" + text)
            send(chat, "پیام دیپلماتیک ارسال شد.")
        else:
            send(chat, "کشور مقصد پیدا نشد.")
        return

    if text == "/income":
        amount = collect_income(p)
        send(chat, "💰 درآمد دریافت‌شده: " + str(amount) + " سکه")
        return

    if text == "/admin":
        if not admin(uid):
            send(chat, "شما مدیر بازی نیستی.")
            return

        if uid in ADMIN_SESSIONS:
            send_admin_panel(chat)
        else:
            ADMIN_LOGIN_PENDING.add(uid)
            send(chat, "🔐 لطفاً رمز ورود پنل مدیریت را در همین گفت‌وگوی خصوصی بفرست.")

        return


    send(chat, "از دکمه‌های منوی اصلی استفاده کن.", main_menu(uid))





# ================= سیستم حمله امتیازی بازی =================

VIP_GAME_POWER = {
    "بمب دوراس": 15000,
    "بمب دیان": 30000,
    "بمب روسن": 50000,
    "بمب جیانگ": 70000,
    "بمب فیلتلا": 100000,
    "بمب ویلدا": 150000,
    "بمب للواس": 300000,
}

def vip_count(p, name):
    value = p.get("vip_equipment", {}).get(name, 0)
    if value is True:
        return 1
    if value is False or value is None:
        return 0
    try:
        return max(0, int(value))
    except Exception:
        return 0

def set_vip_count(p, name, count):
    p.setdefault("vip_equipment", {})
    count = max(0, int(count))
    if count:
        p["vip_equipment"][name] = count
    else:
        p["vip_equipment"].pop(name, None)

def attack_item_points(name):
    if name in VIP_GAME_POWER:
        return VIP_GAME_POWER[name]
    for category in EQUIPMENT_CATEGORIES.values():
        if name in category:
            return max(1, int(category[name]) * 2)
    return 0

def virtual_defense_points(p):
    total = 0
    inventory = p.get("equipment", {})
    for name, count in inventory.items():
        price = EQUIPMENT_CATEGORIES.get("پدافندی", {}).get(name, 0)
        try:
            total += max(0, int(count)) * price * 2
        except Exception:
            pass
    # FATEHAN_RADAR_DEFENSE_BONUS_V1
    radar_bonus = 0.0
    try:
        radar_data = radar_inventory(p)
        if int(radar_data.get("defense", 0) or 0) >= 1:
            radar_bonus += 0.25
        if int(radar_data.get("early", 0) or 0) >= 1:
            radar_bonus += 0.15
    except Exception:
        pass

    return int(total * (1.0 + radar_bonus))

def attack_show_countries(chat, uid):
    rows = []
    for target_uid, target in DB.get("players", {}).items():
        if target_uid == str(uid):
            continue
        if not target.get("country"):
            continue
        rows.append([
            b("🌍 " + str(target["country"]),
              "atk_country:" + str(target_uid))
        ])
    rows.append([b("⬅️ بازگشت", "home")])
    if not rows or len(rows) == 1:
        send(chat, "فعلاً کشور دیگری برای رقابت وجود ندارد.", rows)
        return
    send(chat, "⚔️ کشور مقصد را انتخاب کن:", rows)

def attack_show_categories(chat, uid):
    p = player(uid)
    if not p:
        return
    state = p.setdefault("attack_state", {})
    rows = []
    inventory = p.get("equipment", {})

    for category, items in EQUIPMENT_CATEGORIES.items():
        if category == "پدافندی":
            continue
        count = sum(
            max(0, int(inventory.get(name, 0) or 0))
            for name in items
        )
        if count:
            rows.append([
                b(
                    EQUIPMENT_EMOJIS.get(category, "🎒") +
                    " " + category + " (" + str(count) + ")",
                    "atk_cat:" + str(list(EQUIPMENT_CATEGORIES).index(category))
                )
            ])

    vip_total = sum(vip_count(p, name) for name in VIP_STORE)
    if vip_total:
        rows.append([b("✨ تجهیزات VIP (" + str(vip_total) + ")", "atk_cat:vip")])

    rows.append([b("▶️ اجرای حمله", "atk_execute")])
    rows.append([b("❌ لغو حمله", "atk_cancel")])

    selected = state.get("selected", {})
    selected_text = ""
    if selected:
        selected_text = "\n\n📋 انتخاب‌های ثبت‌شده:\n" + "\n".join(
            "• " + name + ": " + str(count)
            for name, count in selected.items()
        )

    send(chat, "⚔️ انتخاب تجهیزات حمله\nکشور مقصد: " +
         str(state.get("target_name", "نامشخص")) +
         "\nدسته موردنظر را انتخاب کن:" + selected_text, rows)

def attack_show_items(chat, uid, category):
    p = player(uid)
    if not p:
        return

    rows = []
    if category == "vip":
        for index, name in enumerate(VIP_STORE):
            count = vip_count(p, name)
            if count:
                rows.append([
                    b(name + " | موجودی: " + str(count),
                      "atk_item:vip:" + str(index))
                ])
    else:
        categories = list(EQUIPMENT_CATEGORIES)
        if category < 0 or category >= len(categories):
            send(chat, "دسته نامعتبر است.")
            return
        name = categories[category]
        if name == "پدافندی":
            send(chat, "تجهیزات دفاعی در فهرست حمله قرار نمی‌گیرند.")
            return
        for index, item in enumerate(EQUIPMENT_CATEGORIES[name]):
            count = int(p.get("equipment", {}).get(item, 0) or 0)
            if count > 0:
                rows.append([
                    b(item + " | موجودی: " + str(count),
                      "atk_item:" + str(category) + ":" + str(index))
                ])

    rows.append([b("⬅️ بازگشت به دسته‌ها", "atk_categories")])
    send(chat, "🎒 وسیله موردنظر را انتخاب کن:", rows)

def attack_execute(chat, uid):
    p = player(uid)
    if not p:
        return

    state = p.get("attack_state", {})
    target_uid = str(state.get("target", ""))
    target = DB.get("players", {}).get(target_uid)

    if not target or target_uid == str(uid):
        p.pop("attack_state", None)
        save()
        send(chat, "کشور مقصد معتبر نیست.")
        return

    selected = state.get("selected", {})
    if not selected:
        send(chat, "ابتدا حداقل یک وسیله انتخاب کن.")
        return

    attack_power = 0
    for name, amount in selected.items():
        try:
            amount = int(amount)
        except Exception:
            amount = 0
        attack_power += attack_item_points(name) * amount

    if attack_power <= 0:
        send(chat, "قدرت انتخاب‌شده معتبر نیست.")
        return

    defense_power = virtual_defense_points(target)
    success = attack_power > defense_power

    # مصرف موجودی انتخاب‌شده پس از اجرای حمله
    for name, amount in selected.items():
        amount = int(amount)
        if name in VIP_STORE:
            available = vip_count(p, name)
            if amount > available:
                send(chat, "موجودی VIP تغییر کرده است؛ حمله لغو شد.")
                return
        else:
            available = int(p.get("equipment", {}).get(name, 0) or 0)
            if amount > available:
                send(chat, "موجودی تجهیزات تغییر کرده است؛ حمله لغو شد.")
                return

    for name, amount in selected.items():
        amount = int(amount)
        if name in VIP_STORE:
            set_vip_count(p, name, vip_count(p, name) - amount)
        else:
            p.setdefault("equipment", {})
            p["equipment"][name] = max(
                0, int(p["equipment"].get(name, 0) or 0) - amount
            )

    damage = 0
    transferred = 0

    if success:
        p["successful_attacks"] = int(p.get("successful_attacks", 0)) + 1
        damage = min(30, max(1, attack_power // max(1, defense_power + 1)))
        target["health"] = max(
            0, int(target.get("health", 100)) - damage
        )
        transferred = max(0, int(target.get("coins", 0)) // 4)
        target["coins"] = max(0, int(target.get("coins", 0)) - transferred)
        p["coins"] = int(p.get("coins", 0)) + transferred

    save()

    result = "✅ حمله موفق بود." if success else "❌ حمله ناموفق بود."
    attacker_report = (
        "⚔️ گزارش حمله\n\n"
        "🌍 کشور مقصد: " + str(target.get("country", "نامشخص")) +
        "\n📊 امتیاز حمله: " + str(attack_power) +
        "\n🛡 امتیاز دفاعی: " + str(defense_power) +
        "\n" + result +
        "\n❤️ خسارت امتیازی: " + str(damage) +
        "\n💰 سکه منتقل‌شده: " + str(transferred)
    )

    defender_report = (
        "⚔️ گزارش حمله به کشور شما\n\n"
        "🚨 کشور شما: " + str(target.get("country", "نامشخص")) +
        "\n⚔️ کشور مهاجم: " + str(p.get("country", "نامشخص")) +
        "\n📊 قدرت حمله ثبت‌شده: " + str(attack_power) +
        "\n" + ("🔴 نتیجه: حمله موفق بود." if success
               else "🟢 نتیجه: دفاع کشور شما موفق بود.") +
        "\n❤️ خسارت امتیازی کشور: " + str(damage) +
        "\n💰 سکه منتقل‌شده از خزانه: " + str(transferred)
    )

    p.pop("attack_state", None)
    save()

    send(chat, attacker_report, [
        [b("💬 پیام دیپلماتیک", "atk_diplomacy:" + target_uid)],
        [b("⚔️ پاسخ نظامی", "atk_counter:" + target_uid)],
        [b("🏠 منوی اصلی", "home")]
    ])
    send(target_uid, defender_report, [
        [b("💬 پیام دیپلماتیک", "atk_diplomacy:" + str(uid))],
        [b("⚔️ پاسخ نظامی", "atk_counter:" + str(uid))]
    ])


def process_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = query.get("data", "")
    message = query.get("message", {})
    chat = message.get("chat", {}).get("id")

    if not chat:
        answer(cbid, "خطا در دریافت پیام")
        return

    if data == "admin":
        if not admin(uid):
            answer(cbid, "فقط مدیر دسترسی دارد.")
            return

        answer(cbid)
        if uid in ADMIN_SESSIONS:
            send_admin_panel(chat)
        else:
            ADMIN_LOGIN_PENDING.add(uid)
            send(chat, "🔐 برای ورود به پنل مدیریت، رمز را در همین گفت‌وگوی خصوصی بفرست.")
        return

    if data == "admin_logout":
        if not admin(uid):
            answer(cbid, "فقط مدیر دسترسی دارد.")
            return

        ADMIN_SESSIONS.discard(uid)
        ADMIN_LOGIN_PENDING.discard(uid)
        answer(cbid, "از پنل خارج شدی.")
        home(chat)
        return

    if data.startswith("admin_"):
        if not admin(uid):
            answer(cbid, "فقط مدیر دسترسی دارد.")
            return

        if uid not in ADMIN_SESSIONS:
            answer(cbid, "ابتدا با دستور /admin وارد شو.")
            return

    p = player(uid)


    # معمای ریاضی
    if data == "math":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return
        if p.get("math_pending"):
            answer(cbid, "اول معمای قبلی را پاسخ بده.")
            return

        state = fatehan_daily_games(p)
        if state["math"] >= 5:
            answer(cbid, "سهمیه روزانه معما تمام شده است.")
            return

        a = random.randint(5, 30)
        bnum = random.randint(2, 20)
        op = random.choice(["+", "-", "*"])
        if op == "+":
            correct = a + bnum
        elif op == "-":
            correct = a - bnum
        else:
            correct = a * bnum

        token = str(time.time_ns())
        p["math_pending"] = {
            "answer": correct,
            "expires": time.time() + 20,
            "token": token
        }
        state["math"] += 1
        save()
        answer(cbid, "معما شروع شد!")
        send(
            chat,
            "🧩 معمای ریاضی\n\n"
            + str(a) + " " + op + " " + str(bnum) + " = ؟\n\n"
            "⏱ فقط ۲۰ ثانیه فرصت داری.\n"
            "✅ پاسخ درست: ۵۰۰ سکه\n"
            "❌ پاسخ اشتباه یا دیرهنگام: ۲۵۰ سکه جریمه\n"
            "📊 استفاده امروز: " + str(state["math"]) + " از ۵"
        )

        import threading
        timer = threading.Timer(20, fatehan_expire_math, args=(uid, chat, token))
        timer.daemon = True
        timer.start()
        return

    # سنگ کاغذ قیچی
    if data == "rps":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return
        state = fatehan_daily_games(p)
        if state["rps"] >= 5:
            answer(cbid, "سهمیه روزانه تمام شده است.")
            return
        answer(cbid)
        send(
            chat,
            "✊ سنگ، کاغذ یا قیچی را انتخاب کن:",
            [[
                b("✊ سنگ", "rps:rock"),
                b("✋ کاغذ", "rps:paper"),
                b("✌️ قیچی", "rps:scissors")
            ]]
        )
        return

    if data.startswith("rps:"):
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return

        state = fatehan_daily_games(p)
        if state["rps"] >= 5:
            answer(cbid, "سهمیه روزانه تمام شده است.")
            return

        choice = data.split(":", 1)[1]
        choices = {
            "rock": "سنگ",
            "paper": "کاغذ",
            "scissors": "قیچی"
        }
        if choice not in choices:
            answer(cbid, "انتخاب نامعتبر است.")
            return

        computer = random.choice(["rock", "paper", "scissors"])
        state["rps"] += 1

        if choice == computer:
            result = "🤝 مساوی شد! نه جایزه و نه جریمه."
        elif (
            (choice == "rock" and computer == "scissors") or
            (choice == "paper" and computer == "rock") or
            (choice == "scissors" and computer == "paper")
        ):
            p["coins"] = int(p.get("coins", 0)) + 500
            result = "🎉 بردی! ۵۰۰ سکه جایزه گرفتی."
        else:
            deducted = fatehan_penalty(p)
            result = "😅 این بار کامپیوتر برد! جریمه: " + str(deducted) + " سکه"

        save()
        answer(cbid)
        send(
            chat,
            "✊ انتخاب تو: " + choices[choice] + "\n"
            "🤖 انتخاب ربات: " + choices[computer] + "\n\n"
            + result + "\n\n"
            "📊 بازی امروز: " + str(state["rps"]) + " از ۵"
        )
        return

    # گردونه شانس
    if data == "wheel":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return
        state = fatehan_daily_games(p)
        if state["wheel"] == 0:
            answer(cbid, "گردونه رایگان!")
            fatehan_spin_wheel(p, chat)
        elif state["wheel"] == 1:
            answer(cbid)
            send(
                chat,
                "🎡 یک بار رایگان چرخاندی!\n"
                "برای بار دوم می‌توانی ۲۰۰ سکه پرداخت کنی.",
                [[b("🎟 خرید چرخش دوم | ۲۰۰ سکه", "wheel_paid")]]
            )
        else:
            answer(cbid, "سهمیه امروز تمام شده است.")
        return

    if data == "wheel_paid":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return
        state = fatehan_daily_games(p)
        if state["wheel"] != 1:
            answer(cbid, "این چرخش قبلاً استفاده شده یا سهمیه تمام است.")
            return
        if int(p.get("coins", 0)) < 200:
            answer(cbid, "برای چرخش دوم حداقل ۲۰۰ سکه لازم داری.")
            return

        p["coins"] = int(p.get("coins", 0)) - 200
        save()
        answer(cbid, "۲۰۰ سکه پرداخت شد.")
        fatehan_spin_wheel(p, chat)
        return

    # بیانیه کشور
    if data == "statement":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return
        last = int(p.get("last_statement", 0))
        remaining = 120 - (int(time.time()) - last)
        if remaining > 0:
            answer(cbid, "هنوز " + str(remaining) + " ثانیه تا بیانیه بعدی باقی مانده.")
            return
        p["statement_pending"] = True
        save()
        answer(cbid)
        send(
            chat,
            "📣 متن بیانیه کشورت را ارسال کن.\n\n"
            "بیانیه پس از ارسال در کانال اخبار جنگ جهانی فاتحان منتشر می‌شود."
        )
        return


    if data == "noop":
        answer(cbid)
        return

    if data == "home":
        answer(cbid)
        home(chat)
        return

    if data == "admin_vip":
        if not admin(uid):
            answer(cbid, "فقط مدیر دسترسی دارد.")
            return

        buttons = []
        for target_uid, target in DB.get("players", {}).items():
            country = target.get("country", "کشور بدون نام")
            buttons.append([
                b("🌍 " + str(country) + " | شناسه: " + str(target_uid),
                  "admin_vip_country:" + str(target_uid))
            ])

        buttons.append([b("⬅️ بازگشت", "home")])
        send(chat, "✨ مدیریت فروشگاه VIP\\n\\nکشور موردنظر را انتخاب کن:", buttons)
        return

    if data.startswith("admin_vip_country:"):
        if not admin(uid):
            answer(cbid, "فقط مدیر دسترسی دارد.")
            return

        target_uid = data.split(":", 1)[1]
        target = DB.get("players", {}).get(target_uid)

        if not target:
            answer(cbid, "کشور پیدا نشد.")
            return

        vip = target.setdefault("vip_equipment", {})
        country = target.get("country", "کشور")

        buttons = []
        for name, price in VIP_STORE.items():
            status = "✅ فعال" if vip.get(name) else "🔒 غیرفعال"
            buttons.append([
                b(f"{status} | {name} | {price:,} تومان",
                  f"admin_vip_toggle:{target_uid}:{name}")
            ])

        buttons.append([b("⬅️ فهرست کشورها", "admin_vip")])
        send(chat, f"✨ مدیریت VIP کشور {country}\\nشناسه: {target_uid}\\n\\nبرای تغییر وضعیت هر محصول روی آن بزن:", buttons)
        return

    if data.startswith("admin_vip_toggle:"):
        if not admin(uid):
            answer(cbid, "فقط مدیر دسترسی دارد.")
            return

        parts = data.split(":", 2)
        if len(parts) != 3:
            answer(cbid, "درخواست نامعتبر است.")
            return

        target_uid, name = parts[1], parts[2]
        target = DB.get("players", {}).get(target_uid)

        if not target or name not in VIP_STORE:
            answer(cbid, "کشور یا محصول پیدا نشد.")
            return

        vip = target.setdefault("vip_equipment", {})

        if vip.get(name):
            vip.pop(name, None)
            message = "🔒 محصول برای این کشور غیرفعال شد."
        else:
            vip[name] = True
            message = "✅ محصول برای این کشور فعال شد."

        save()
        answer(cbid, message)

        country = target.get("country", "کشور")
        buttons = []
        for item, price in VIP_STORE.items():
            status = "✅ فعال" if vip.get(item) else "🔒 غیرفعال"
            buttons.append([
                b(f"{status} | {item} | {price:,} تومان",
                  f"admin_vip_toggle:{target_uid}:{item}")
            ])

        buttons.append([b("⬅️ فهرست کشورها", "admin_vip")])
        send(chat, f"✨ مدیریت VIP کشور {country}\\nشناسه: {target_uid}", buttons)
        return

    if not p:
        answer(cbid, "ابتدا ثبت‌نام کن.")
        return

    finish_research(p)


    # نمایش کشورهای مقصد
    if data == "transfer":
        rows = []
        for target_uid, target in DB.get("players", {}).items():
            if str(target_uid) == uid:
                continue
            rows.append([
                b(
                    "🌍 " + str(target.get("country", "کشور")),
                    "tr_to:" + str(target_uid)
                )
            ])
        rows.append([b("⬅️ بازگشت", "home")])
        send(chat, "🔄 انتقال دارایی\n\nکشور مقصد را انتخاب کن:", rows)
        answer(cbid)
        return

    # انتخاب کشور مقصد
    if data.startswith("tr_to:"):
        target_uid = data.split(":", 1)[1]
        target = DB.get("players", {}).get(target_uid)

        if not target or target_uid == uid:
            answer(cbid, "کشور مقصد معتبر نیست.")
            return

        p["transfer_state"] = {"target": target_uid}
        save()

        send(
            chat,
            "🔄 انتقال به کشور " + str(target.get("country", "")) +
            "\n\nنوع دارایی را انتخاب کن:",
            [
                [b("💰 سکه", "tr_kind:coins")],
                [b("⚔️ تجهیزات عادی", "tr_kind:equip")],
                [b("⭐ تجهیزات VIP", "tr_kind:vip")],
                [b("⬅️ بازگشت", "transfer")]
            ]
        )
        answer(cbid)
        return

    # انتخاب نوع دارایی
    if data.startswith("tr_kind:"):
        state = p.get("transfer_state", {})
        target_uid = str(state.get("target", ""))
        target = DB.get("players", {}).get(target_uid)
        kind = data.split(":", 1)[1]

        if not target or kind not in ("coins", "equip", "vip"):
            answer(cbid, "درخواست معتبر نیست.")
            return

        if kind == "coins":
            p["transfer_pending"] = {
                "target": target_uid,
                "kind": "coins"
            }
            save()
            send(chat, "💰 مقدار سکه‌ای که می‌خواهی منتقل کنی را بفرست:")
            answer(cbid)
            return

        rows = []

        if kind == "equip":
            inventory = p.get("equipment", {})
            for name, count in inventory.items():
                try:
                    count = int(count)
                except Exception:
                    count = 0
                if count > 0 and name in EQUIPMENT:
                    rows.append([
                        b(
                            str(name) + " | موجودی: " + str(count),
                            "tr_item:equip:" + str(name)
                        )
                    ])
        else:
            for name in VIP_STORE:
                count = vip_count(p, name)
                if count > 0:
                    rows.append([
                        b(
                            str(name) + " | موجودی: " + str(count),
                            "tr_item:vip:" + str(name)
                        )
                    ])

        rows.append([b("⬅️ بازگشت", "transfer")])

        if len(rows) == 1:
            send(chat, "موجودی قابل انتقال در این بخش نداری.", rows)
        else:
            send(chat, "یک مورد را برای انتقال انتخاب کن:", rows)

        answer(cbid)
        return

    # انتخاب وسیله برای انتقال
    if data.startswith("tr_item:"):
        parts = data.split(":", 2)
        if len(parts) != 3:
            answer(cbid, "درخواست نامعتبر است.")
            return

        kind, name = parts[1], parts[2]
        state = p.get("transfer_state", {})
        target_uid = str(state.get("target", ""))

        if not DB.get("players", {}).get(target_uid) or target_uid == uid:
            answer(cbid, "کشور مقصد پیدا نشد.")
            return

        if kind == "equip":
            if name not in EQUIPMENT:
                answer(cbid, "تجهیزات معتبر نیست.")
                return
            available = int(p.get("equipment", {}).get(name, 0) or 0)
        elif kind == "vip":
            if name not in VIP_STORE:
                answer(cbid, "محصول VIP معتبر نیست.")
                return
            available = vip_count(p, name)
        else:
            answer(cbid, "نوع دارایی معتبر نیست.")
            return

        if available < 1:
            answer(cbid, "این مورد موجودی ندارد.")
            return

        p["transfer_pending"] = {
            "target": target_uid,
            "kind": kind,
            "name": name
        }
        save()

        send(
            chat,
            "🎁 مورد انتخاب‌شده: " + name +
            "\n📦 موجودی فعلی: " + str(available) +
            "\n\nتعداد موردنظر برای انتقال را به‌صورت عدد بفرست:"
        )
        answer(cbid)
        return

    # قبول یا رد درخواست انتقال
    if data.startswith("tr_accept:") or data.startswith("tr_reject:"):
        action, request_id = data.split(":", 1)
        request = DB.get("transfer_requests", {}).get(request_id)

        if not request or request.get("status") != "pending":
            answer(cbid, "این درخواست قبلاً تعیین تکلیف شده است.")
            return

        if str(request.get("target")) != uid:
            answer(cbid, "این درخواست متعلق به کشور شما نیست.")
            return

        sender_uid = str(request.get("sender"))
        sender = DB.get("players", {}).get(sender_uid)
        kind = request.get("kind")
        name = request.get("name")
        amount = int(request.get("amount", 0))

        if action == "tr_reject":
            if sender:
                if kind == "coins":
                    sender["coins"] = int(sender.get("coins", 0)) + amount
                elif kind == "equip":
                    sender.setdefault("equipment", {})
                    sender["equipment"][name] = (
                        int(sender["equipment"].get(name, 0) or 0) + amount
                    )
                elif kind == "vip":
                    set_vip_count(
                        sender, name, vip_count(sender, name) + amount
                    )

            request["status"] = "rejected"
            save()
            answer(cbid, "درخواست رد شد.")
            send(chat, "❌ انتقال رد شد و دارایی به فرستنده بازگشت.")
            if sender:
                send(sender_uid, "❌ کشور مقصد درخواست انتقال را رد کرد؛ دارایی به موجودی تو برگشت.")
            return

        if not sender:
            answer(cbid, "کشور فرستنده پیدا نشد.")
            return

        if kind == "coins":
            p["coins"] = int(p.get("coins", 0)) + amount
        elif kind == "equip":
            if name not in EQUIPMENT:
                answer(cbid, "تجهیزات نامعتبر است.")
                return
            p.setdefault("equipment", {})
            p["equipment"][name] = int(p["equipment"].get(name, 0) or 0) + amount
        elif kind == "vip":
            if name not in VIP_STORE:
                answer(cbid, "تجهیزات VIP نامعتبر است.")
                return
            set_vip_count(p, name, vip_count(p, name) + amount)
        else:
            answer(cbid, "نوع دارایی نامعتبر است.")
            return

        request["status"] = "accepted"
        save()
        answer(cbid, "انتقال با موفقیت انجام شد.")
        send(chat, "✅ دارایی با موفقیت به کشور شما اضافه شد.")
        send(
            sender_uid,
            "✅ کشور " + str(p.get("country", "مقصد")) +
            " درخواست انتقال تو را پذیرفت."
        )
        return

    if data == "country":
        collect_income(p)
        send(chat, country_info(p), [[b("⬅️ بازگشت", "home")]])
        answer(cbid)
        return

    if data == "economy":
        rows = []
        for name, (price, income) in ECONOMY.items():
            rows.append([b(
                f"{name} | {price} سکه | درآمد {income}",
                "buyeco:" + name
            )])
        rows.append([b("⬅️ بازگشت", "home")])
        send(chat, "🏭 اقتصاد کشور\nیک کارخانه انتخاب کن:", rows)
        answer(cbid)
        return

    if data == "infra":
        rows = []
        for name, (price, bonus) in INFRA.items():
            rows.append([b(
                f"{name} | {price} سکه",
                "buyinfra:" + name
            )])
        rows.append([b("⬅️ بازگشت", "home")])
        send(chat, "🏗 زیرساخت کشور:", rows)
        answer(cbid)
        return

    if data == "equipment":
        rows = []
        for category in EQUIPMENT_CATEGORIES:
            rows.append([b(EQUIPMENT_EMOJIS[category] + " " + category, "equipcat:" + category)])
        rows.append([b("⬅️ بازگشت", "home")])
        send(chat, "🏪 فروشگاه تجهیزات کشور:", rows)
        answer(cbid)
        return

    if data.startswith("equipcat:"):
        category = data.split(":", 1)[1]
        if category not in EQUIPMENT_CATEGORIES:
            answer(cbid, "دسته نامعتبر است.")
            return

        rows = []
        for name, price in EQUIPMENT_CATEGORIES[category].items():
            rows.append([b(
                f"{name} | {price} سکه",
                "buyequip:" + name
            )])
        rows.append([b("⬅️ بازگشت", "equipment")])
        send(chat, EQUIPMENT_EMOJIS[category] + " تجهیزات دسته " + category + ":", rows)
        answer(cbid)
        return

    if data == "military_buildings":
        rows = []
        for name, (price, bonus) in MILITARY_BUILDINGS.items():
            rows.append([
                b(f"{name} | {price} سکه", "buymilitary:" + name)
            ])
        rows.append([b("⬅️ بازگشت", "home")])
        send(chat, "🏰 ساختمان‌های نظامی کشور\\nبرای خرید یک ساختمان انتخاب کن:", rows)
        answer(cbid)
        return

    if data.startswith("buymilitary:"):
        name = data[len("buymilitary:"):]
        result = buy(p, "military", name)
        send(chat, result)
        answer(cbid)
        return

    if data == "technology":
        show_technology(chat, p)
        answer(cbid)
        return

    if data == "techcheck":
        completed = finish_research(p)
        if completed:
            send(chat, "✅ تحقیقات تکمیل‌شده:\n" + "\n".join(completed))
        else:
            send(chat, "هنوز تحقیقی تکمیل نشده است.")
        answer(cbid)
        return

    if data.startswith("tech:"):
        name = data[5:]
        result = start_research(p, name)
        send(chat, result)
        answer(cbid)
        return

    if data.startswith("buyeco:"):
        name = data[7:]
        send(chat, buy(p, "eco", name))
        answer(cbid)
        return

    if data.startswith("buyinfra:"):
        name = data[9:]
        send(chat, buy(p, "infra", name))
        answer(cbid)
        return

    if data.startswith("buyequip:"):
        name = data[9:]
        send(chat, buy(p, "equip", name))
        answer(cbid)
        return

    if data == "special":
        buttons = []
        for name, price in VIP_STORE.items():
            buttons.append([
                b(f"💣 {name} | {price:,} تومان", "vip_item:" + name)
            ])
        buttons.append([b("⬅️ بازگشت", "home")])
        send(chat, "✨ فروشگاه تجهیزات ویژه VIP\n\nبرای مشاهده اطلاعات خرید، یک محصول را انتخاب کن:", buttons)
        return

    if data.startswith("vip_item:"):
        name = data.split(":", 1)[1]
        if name not in VIP_STORE:
            answer(cbid, "این محصول وجود ندارد.")
            return
        price = VIP_STORE[name]
        send(
            chat,
            f"💣 {name}\n\n💰 قیمت: {price:,} تومان\n\nبرای خرید به مدیر بازی پیام بده:\n@amir_eaea\n\nپس از پرداخت دستی، مدیر این محصول را برای کشور تو فعال می‌کند.",
            [[b("⬅️ بازگشت به فروشگاه", "special")],
             [b("🏠 منوی اصلی", "home")]]
        )
        return

    if data == "rules":
        send(
            chat,
            "📜 قوانین جنگ جهانی فاتحان\n\n"
            "۱. هر بازیکن فقط یک کشور دارد.\n"
            "۲. احترام به دیگر بازیکنان الزامی است.\n"
            "۳. درآمد کارخانه‌ها هر ۲۴ ساعت قابل دریافت است.\n"
            "۴. هر تحقیق فناوری ۲۵ ساعت طول می‌کشد.\n"
            "۵. رقابت‌ها امتیازی و داستانی هستند.\n"
            "۶. تقلب و سوءاستفاده ممنوع است.",
            [[b("⬅️ بازگشت", "home")]]
        )
        answer(cbid)
        return


    # شروع حمله
    if data == "battle":
        answer(cbid)
        attack_show_countries(chat, uid)
        return

    if data.startswith("atk_country:"):
        target_uid = data.split(":", 1)[1]
        target = DB.get("players", {}).get(target_uid)
        if not target or target_uid == uid:
            answer(cbid, "کشور مقصد معتبر نیست.")
            return
        p["attack_state"] = {
            "target": target_uid,
            "target_name": target.get("country", "کشور"),
            "selected": {}
        }
        save()
        answer(cbid)
        attack_show_categories(chat, uid)
        return

    if data == "atk_categories":
        answer(cbid)
        attack_show_categories(chat, uid)
        return

    if data.startswith("atk_cat:"):
        value = data.split(":", 1)[1]
        if value == "vip":
            category = "vip"
        else:
            try:
                category = int(value)
            except Exception:
                answer(cbid, "دسته نامعتبر است.")
                return
        answer(cbid)
        attack_show_items(chat, uid, category)
        return

    if data.startswith("atk_item:"):
        parts = data.split(":")
        try:
            if parts[1] == "vip":
                names = list(VIP_STORE)
                index = int(parts[2])
                name = names[index]
                is_vip = True
            else:
                category_index = int(parts[1])
                item_index = int(parts[2])
                category_name = list(EQUIPMENT_CATEGORIES)[category_index]
                if category_name == "پدافندی":
                    answer(cbid, "این دسته دفاعی است.")
                    return
                name = list(EQUIPMENT_CATEGORIES[category_name])[item_index]
                is_vip = False
        except Exception:
            answer(cbid, "وسیله پیدا نشد.")
            return

        available = (
            vip_count(p, name) if is_vip
            else int(p.get("equipment", {}).get(name, 0) or 0)
        )
        if available <= 0:
            answer(cbid, "موجودی این وسیله تمام شده است.")
            return

        p["attack_pending"] = {"name": name, "vip": is_vip}
        save()
        answer(cbid)
        send(chat, "🔢 چند عدد از «" + name +
             "» را می‌خواهی انتخاب کنی؟\nموجودی: " + str(available))
        return

    if data == "atk_execute":
        answer(cbid)
        attack_execute(chat, uid)
        return

    if data == "atk_cancel":
        p.pop("attack_state", None)
        p.pop("attack_pending", None)
        save()
        answer(cbid, "حمله لغو شد.")
        home(chat)
        return

    if data.startswith("atk_diplomacy:"):
        target_uid = data.split(":", 1)[1]
        if target_uid not in DB.get("players", {}):
            answer(cbid, "کشور مقصد پیدا نشد.")
            return
        p["diplomacy_pending"] = target_uid
        save()
        answer(cbid)
        send(chat, "💬 پیام دیپلماتیک خود را ارسال کن:")
        return

    if data.startswith("atk_counter:"):
        target_uid = data.split(":", 1)[1]
        target = DB.get("players", {}).get(target_uid)
        if not target:
            answer(cbid, "کشور پیدا نشد.")
            return
        p["attack_state"] = {
            "target": target_uid,
            "target_name": target.get("country", "کشور"),
            "selected": {}
        }
        save()
        answer(cbid)
        attack_show_categories(chat, uid)
        return

    answer(cbid, "این بخش در قسمت بعدی فعال می‌شود.")




# ================= FATEHAN_SOCIAL_V1 =================

BAD_ALLIANCE_WORDS = {
    "کثافت", "حرامزاده", "احمق", "فحش", "بی‌شعور",
    "fuck", "shit", "bitch"
}

def social_save():
    DB.setdefault("alliances", {})
    DB.setdefault("gift_codes", {})
    DB.setdefault("next_alliance", 1)
    DB.setdefault("social_admin_state", {})
    save()

def social_clean_name(name):
    name = " ".join(str(name).strip().split())
    if len(name) < 3 or len(name) > 30:
        return None
    if any(x in name.casefold() for x in BAD_ALLIANCE_WORDS):
        return None
    if not re.fullmatch(r"[\wآ-ی‌ ـ-]+", name):
        return None
    for alliance in DB.get("alliances", {}).values():
        if alliance.get("name", "").casefold() == name.casefold():
            return None
    return name

def social_alliance_of(uid):
    p = player(uid)
    if not p:
        return None
    aid = p.get("alliance")
    if not aid:
        return None
    alliance = DB.get("alliances", {}).get(str(aid))
    if not alliance:
        p["alliance"] = None
        social_save()
        return None
    return alliance

def social_alliance_info(a):
    members = a.get("members", [])
    lines = [
        "🤝 اطلاعات اتحاد",
        "",
        "🏷 نام: " + str(a.get("name", "بدون نام")),
        "📜 بیوگرافی: " + str(a.get("bio", "بدون توضیح")),
        "👑 رهبر: " + str(a.get("leader_country", "نامشخص")),
        "👥 تعداد اعضا: " + str(len(members)),
        "",
        "🌍 اعضای اتحاد:"
    ]
    for member in members:
        mp = player(member)
        if mp:
            lines.append("• " + str(mp.get("country", "کشور")))
    lines += [
        "",
        "🔑 کد دعوت: " + str(a.get("invite_code", "نامشخص"))
    ]
    return "\n".join(lines)

def social_alliance_menu(chat, uid):
    p = player(uid)
    a = social_alliance_of(uid)
    if a:
        rows = [
            [b("📋 مشخصات اتحاد", "alliance_info")],
            [b("👥 اعضای اتحاد", "alliance_members")],
            [b("🔑 کد دعوت من", "alliance_code")]
        ]
        if str(a.get("leader")) == str(uid):
            rows.append([b("📜 تغییر بیوگرافی", "alliance_bio")])
        rows.append([b("🚪 خروج از اتحاد", "alliance_leave")])
        rows.append([b("⬅️ بازگشت", "home")])
        send(chat, "🤝 مدیریت اتحاد\n\nتو عضو اتحاد «" + a["name"] + "» هستی.", rows)
    else:
        rows = [
            [b("🏗 ساخت اتحاد | ۵۰۰۰ سکه", "alliance_create")],
            [b("🔑 ورود با کد دعوت", "alliance_join")],
            [b("⬅️ بازگشت", "home")]
        ]
        send(chat, "🤝 بخش اتحادها\n\nمی‌توانی اتحاد خودت را بسازی یا با کد دعوت به اتحاد دیگری بپیوندی.", rows)

def social_make_code():
    alphabet = string.ascii_uppercase + string.digits
    return "FC-" + "".join(secrets.choice(alphabet) for _ in range(8))

def social_gift_menu(chat):
    send(
        chat,
        "🎁 کد هدیه\n\nکد هدیه‌ای که دریافت کرده‌ای را وارد کن:",
        [[b("⬅️ بازگشت", "home")]]
    )

def social_admin_panel(chat):
    send(chat, "🛠 پنل مدیریت جنگ جهانی فاتحان", [
        [b("📊 آمار بازی", "admin_stats")],
        [b("💰 افزایش سکه", "admin_money")],
        [b("📢 پیام همگانی", "admin_broadcast")],
        [b("🎁 ساخت کد هدیه", "admin_gift")],
        [b("💬 پیام به کاربر", "goud_admin_message")],
        [b("🪙 سکه همگانی", "goud_admin_global_coins")],
        [b("🚫 مسدود کردن کاربر", "goud_admin_block")],
        [b("✨ مدیریت فروشگاه VIP", "admin_vip")],
        [b("🔒 خروج از پنل", "admin_logout")],
        [b("⬅️ بازگشت", "home")]
    ])

def social_admin_country_list(chat, action):
    rows = []
    for target_uid, target in DB.get("players", {}).items():
        if target.get("country"):
            rows.append([
                b(
                    "🌍 " + str(target["country"]),
                    action + ":" + str(target_uid)
                )
            ])
    rows.append([b("⬅️ بازگشت", "admin")])
    send(chat, "کشور موردنظر را انتخاب کن:", rows)

def social_admin_stats(chat):
    players = DB.get("players", {})
    alliances = DB.get("alliances", {})
    gifts = DB.get("gift_codes", {})
    coins = sum(int(p.get("coins", 0) or 0) for p in players.values())
    send(
        chat,
        "📊 آمار بازی\n\n"
        "🌍 تعداد کشورها: " + str(len(players)) + "\n"
        "🤝 تعداد اتحادها: " + str(len(alliances)) + "\n"
        "🎁 تعداد کدهای هدیه: " + str(len(gifts)) + "\n"
        "💰 مجموع سکه کشورها: " + str(coins)
    )

def social_gift_add_menu(chat, ast):
    details = []
    if int(ast.get("coins", 0) or 0):
        details.append("🪙 سکه: " + str(ast["coins"]))
    if ast.get("equipment"):
        details.append("🎒 تجهیزات عادی:")
        details.extend("• " + n + " × " + str(c)
                       for n, c in ast["equipment"].items())
    if ast.get("vip_equipment"):
        details.append("✨ تجهیزات VIP:")
        details.extend("• " + n + " × " + str(c)
                       for n, c in ast["vip_equipment"].items())

    rows = []
    if ast.get("allow_normal"):
        rows.append([b("➕ افزودن تجهیزات عادی", "admin_gift_add_normal")])
    if ast.get("allow_vip"):
        rows.append([b("➕ افزودن تجهیزات VIP", "admin_gift_add_vip")])
    rows.append([b("✅ پایان انتخاب تجهیزات", "admin_gift_finish_items")])
    summary = "\n".join(details) if details else "هنوز تجهیزی انتخاب نشده"
    send(chat, "🎁 جایزه فعلی:\n" + summary
         + "\n\nمی‌توانی چند تجهیز اضافه کنی:", rows)

def social_process_message(msg):
    chat = msg.get("chat", {}).get("id")
    uid = str(msg.get("from", {}).get("id", ""))
    text = (msg.get("text") or "").strip()

    if not chat or not uid:
        return False

    p = player(uid)
    if not p:
        return False

    # ورود با کد هدیه
    state = p.get("social_state")
    if state:
        if state == "gift":
            code = text.strip().upper()
            gift = DB.get("gift_codes", {}).get(code)
            if not isinstance(gift, dict):
                send(chat, "❌ کد هدیه معتبر نیست.")
                return True
            if code in p.setdefault("used_gifts", []):
                send(chat, "⚠️ این کد را قبلاً استفاده کرده‌ای.")
                return True
            if int(gift.get("used", 0)) >= int(gift.get("max_uses", 0)):
                send(chat, "❌ ظرفیت استفاده از این کد تمام شده است.")
                return True

            # پشتیبانی از کدهای قدیمی فقط‌سکه
            coins = max(0, int(gift.get("coins", 0) or 0))
            normal = gift.get("equipment", {})
            vip = gift.get("vip_equipment", {})
            if not isinstance(normal, dict):
                normal = {}
            if not isinstance(vip, dict):
                vip = {}

            valid_normal = {}
            for name, amount in normal.items():
                try:
                    amount = int(amount)
                except (TypeError, ValueError):
                    continue
                if name in EQUIPMENT and amount > 0:
                    valid_normal[name] = amount

            valid_vip = {}
            for name, amount in vip.items():
                try:
                    amount = int(amount)
                except (TypeError, ValueError):
                    continue
                if name in VIP_STORE and amount > 0:
                    valid_vip[name] = amount

            if coins <= 0 and not valid_normal and not valid_vip:
                send(chat, "❌ این کد هدیه جایزه معتبری ندارد.")
                return True

            if coins:
                p["coins"] = int(p.get("coins", 0)) + coins
            if valid_normal:
                inventory = p.setdefault("equipment", {})
                for name, amount in valid_normal.items():
                    inventory[name] = int(inventory.get(name, 0) or 0) + amount
            if valid_vip:
                for name, amount in valid_vip.items():
                    set_vip_count(p, name, vip_count(p, name) + amount)

            p["used_gifts"].append(code)
            gift["used"] = int(gift.get("used", 0)) + 1
            p.pop("social_state", None)
            social_save()

            result = "🎉 کد هدیه با موفقیت ثبت شد!\n\n"
            if coins:
                result += "🪙 سکه دریافتی: " + str(coins) + "\n"
            if valid_normal:
                result += "🎒 تجهیزات عادی:\n"
                for name, amount in valid_normal.items():
                    result += "• " + name + " × " + str(amount) + "\n"
            if valid_vip:
                result += "✨ تجهیزات ویژه VIP:\n"
                for name, amount in valid_vip.items():
                    result += "• " + name + " × " + str(amount) + "\n"
            send(chat, result)
            return True

        if state == "alliance_name":
            name = social_clean_name(text)
            if not name:
                send(chat, "❌ نام نامعتبر یا تکراری است.\nنامی بین ۳ تا ۳۰ حرف انتخاب کن. هزینه ساخت به تو برگشت داده شد.")
                p["coins"] = int(p.get("coins", 0)) + 5000
                p.pop("social_state", None)
                social_save()
                return True
            p["social_state"] = "alliance_bio_new"
            p["social_alliance_name"] = name
            social_save()
            send(chat, "✅ نام اتحاد پذیرفته شد.\n\nحالا بیوگرافی یا توضیح اتحاد را بفرست:")
            return True

        if state == "alliance_bio_new":
            bio = text.strip()
            if len(bio) < 3 or len(bio) > 250:
                send(chat, "بیوگرافی باید بین ۳ تا ۲۵۰ حرف باشد.")
                return True
            name = p.pop("social_alliance_name", "")
            aid = str(DB.get("next_alliance", 1))
            DB["next_alliance"] = int(aid) + 1
            code = social_make_code()
            DB.setdefault("alliances", {})[aid] = {
                "name": name,
                "bio": bio,
                "leader": uid,
                "leader_country": p.get("country", "کشور"),
                "members": [uid],
                "invite_code": code,
                "created_at": int(time.time())
            }
            p["alliance"] = aid
            p.pop("social_state", None)
            social_save()
            send(
                chat,
                "🎉 اتحاد تو ساخته شد!\n\n"
                + social_alliance_info(DB["alliances"][aid])
                + "\n\nکد را برای دعوت دوستانت بفرست."
            )
            return True

        if state == "alliance_join":
            code = text.strip().upper()
            found = None
            for aid, a in DB.get("alliances", {}).items():
                if str(a.get("invite_code", "")).upper() == code:
                    found = (aid, a)
                    break
            p.pop("social_state", None)
            if not found:
                social_save()
                send(chat, "❌ کد دعوت پیدا نشد.")
                return True
            aid, a = found
            if p.get("alliance"):
                send(chat, "⚠️ ابتدا باید از اتحاد فعلی خارج شوی.")
                return True
            if uid not in a.setdefault("members", []):
                a["members"].append(uid)
            p["alliance"] = aid
            social_save()
            send(chat, "🎉 به اتحاد «" + a["name"] + "» پیوستی!")
            send(str(a["leader"]), "👥 کشور " + str(p.get("country")) + " به اتحاد تو پیوست.")
            return True

        if state == "alliance_bio_edit":
            a = social_alliance_of(uid)
            if not a or str(a.get("leader")) != uid:
                p.pop("social_state", None)
                social_save()
                send(chat, "دسترسی تغییر بیوگرافی را نداری.")
                return True
            if len(text) < 3 or len(text) > 250:
                send(chat, "بیوگرافی باید بین ۳ تا ۲۵۰ حرف باشد.")
                return True
            a["bio"] = text
            p.pop("social_state", None)
            social_save()
            send(chat, "✅ بیوگرافی اتحاد به‌روزرسانی شد.")
            return True

    # وضعیت‌های پنل مدیریت
    if admin(uid) and uid in ADMIN_SESSIONS:
        ast = DB.setdefault("social_admin_state", {}).get(uid)
        if ast:
            if ast.get("type") == "money":
                if not text.isdigit() or int(text) < 1:
                    send(chat, "مقدار باید عدد مثبت باشد.")
                    return True
                target = player(ast["target"])
                if not target:
                    DB["social_admin_state"].pop(uid, None)
                    social_save()
                    send(chat, "کشور پیدا نشد.")
                    return True
                amount = int(text)
                target["coins"] = int(target.get("coins", 0)) + amount
                DB["social_admin_state"].pop(uid, None)
                social_save()
                send(chat, "✅ " + str(amount) + " سکه به کشور " + str(target.get("country")) + " اضافه شد.")
                send(ast["target"], "🎁 مدیر بازی " + str(amount) + " سکه به کشورت اضافه کرد.")
                return True

            if ast.get("type") == "broadcast":
                DB["social_admin_state"].pop(uid, None)
                social_save()
                count = 0
                for target_uid, target in DB.get("players", {}).items():
                    if target.get("country"):
                        try:
                            send(target_uid, "📢 پیام مدیریت\n\n" + text)
                            count += 1
                        except Exception as e:
                            print("Broadcast error:", repr(e))
                send(chat, "✅ پیام برای " + str(count) + " کشور ارسال شد.")
                return True

            if ast.get("type") == "gift_coin_amount":
                if not text.isdigit() or int(text) < 1:
                    send(chat, "مقدار سکه باید عدد مثبت باشد.")
                    return True
                ast["coins"] = int(text)
                if ast.get("allow_normal") or ast.get("allow_vip"):
                    ast["type"] = "gift_add_menu"
                    social_save()
                    social_gift_add_menu(chat, ast)
                else:
                    ast["type"] = "gift_uses"
                    social_save()
                    send(chat, "🔢 حداکثر چند بار قابل استفاده باشد؟")
                return True

            if ast.get("type") == "gift_item_qty":
                if not text.isdigit() or int(text) < 1:
                    send(chat, "تعداد تجهیز باید عدد مثبت باشد.")
                    return True
                amount = int(text)
                name = ast.get("item_name", "")
                kind = ast.get("item_kind", "")
                if kind == "normal" and name in EQUIPMENT:
                    rewards = ast.setdefault("equipment", {})
                elif kind == "vip" and name in VIP_STORE:
                    rewards = ast.setdefault("vip_equipment", {})
                else:
                    send(chat, "❌ تجهیز انتخاب‌شده معتبر نیست.")
                    ast["type"] = "gift_add_menu"
                    social_save()
                    social_gift_add_menu(chat, ast)
                    return True
                rewards[name] = int(rewards.get(name, 0) or 0) + amount
                ast.pop("item_name", None)
                ast.pop("item_kind", None)
                ast["type"] = "gift_add_menu"
                social_save()
                social_gift_add_menu(chat, ast)
                return True

            if ast.get("type") == "gift_uses":
                if not text.isdigit() or int(text) < 1:
                    send(chat, "تعداد استفاده باید عدد مثبت باشد.")
                    return True
                code = social_make_code()
                while code in DB.setdefault("gift_codes", {}):
                    code = social_make_code()
                gift = {
                    "coins": int(ast.get("coins", 0) or 0),
                    "equipment": dict(ast.get("equipment", {})),
                    "vip_equipment": dict(ast.get("vip_equipment", {})),
                    "max_uses": int(text),
                    "used": 0,
                    "created_by": uid,
                    "created_at": int(time.time())
                }
                DB["gift_codes"][code] = gift
                DB["social_admin_state"].pop(uid, None)
                social_save()

                details = []
                if gift["coins"]:
                    details.append("🪙 سکه: " + str(gift["coins"]))
                if gift["equipment"]:
                    details.append("🎒 تجهیزات عادی:")
                    details.extend("• " + n + " × " + str(c)
                                   for n, c in gift["equipment"].items())
                if gift["vip_equipment"]:
                    details.append("✨ تجهیزات VIP:")
                    details.extend("• " + n + " × " + str(c)
                                   for n, c in gift["vip_equipment"].items())
                send(chat, "🎉 کد هدیه ساخته شد!\n\n"
                     + "\n".join(details)
                     + "\n👥 ظرفیت: " + str(text) + " نفر")
                # پیام مستقل کد برای کپی آسان با لمس طولانی
                send(chat, code)
                return True
    return False

def social_process_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = query.get("data", "")
    chat = query.get("message", {}).get("chat", {}).get("id")
    if not chat:
        return False

    p = player(uid)

    # مدیریت؛ فقط مدیر واردشده
    if data.startswith("admin_") and data not in ("admin_logout",):
        if not admin(uid) or uid not in ADMIN_SESSIONS:
            answer(cbid, "ابتدا به‌عنوان مدیر وارد شو.")
            return True

    if data == "admin_stats":
        answer(cbid)
        social_admin_stats(chat)
        return True

    if data == "admin_money":
        answer(cbid)
        social_admin_country_list(chat, "adm_money_user")
        return True

    if data.startswith("adm_money_user:"):
        target = data.split(":", 1)[1]
        if not player(target):
            answer(cbid, "کشور پیدا نشد.")
            return True
        DB.setdefault("social_admin_state", {})[uid] = {
            "type": "money",
            "target": target
        }
        social_save()
        answer(cbid)
        send(chat, "💰 مقدار سکه‌ای که باید به این کشور اضافه شود را بفرست:")
        return True

    if data == "admin_broadcast":
        DB.setdefault("social_admin_state", {})[uid] = {"type": "broadcast"}
        social_save()
        answer(cbid)
        send(chat, "📢 متن پیام همگانی را ارسال کن:")
        return True

    if data == "admin_gift":
        DB.setdefault("social_admin_state", {})[uid] = {"type": "gift_kind"}
        social_save()
        answer(cbid)
        send(chat, "🎁 نوع جایزه کد هدیه را انتخاب کن:", [
            [b("🪙 فقط سکه", "admin_gift_kind:coins")],
            [b("🎒 فقط تجهیزات عادی", "admin_gift_kind:normal")],
            [b("✨ فقط تجهیزات VIP", "admin_gift_kind:vip")],
            [b("🪙 سکه + تجهیزات عادی", "admin_gift_kind:coins_normal")],
            [b("🪙 سکه + تجهیزات VIP", "admin_gift_kind:coins_vip")],
            [b("🎁 سکه + عادی + VIP", "admin_gift_kind:all")]
        ])
        return True

    if data.startswith("admin_gift_kind:"):
        kind = data.split(":", 1)[1]
        choices = {
            "coins": (True, False, False),
            "normal": (False, True, False),
            "vip": (False, False, True),
            "coins_normal": (True, True, False),
            "coins_vip": (True, False, True),
            "all": (True, True, True)
        }
        if kind not in choices:
            answer(cbid, "نوع جایزه نامعتبر است.")
            return True
        has_coins, has_normal, has_vip = choices[kind]
        ast = {
            "allow_normal": has_normal, "allow_vip": has_vip,
            "coins": 0, "equipment": {}, "vip_equipment": {}
        }
        DB.setdefault("social_admin_state", {})[uid] = ast
        if has_coins:
            ast["type"] = "gift_coin_amount"
            send(chat, "🪙 مقدار سکه جایزه هر نفر را وارد کن:")
        else:
            ast["type"] = "gift_add_menu"
            social_gift_add_menu(chat, ast)
        social_save()
        answer(cbid)
        return True

    if data == "admin_gift_add_normal":
        ast = DB.setdefault("social_admin_state", {}).get(uid, {})
        if ast.get("type") != "gift_add_menu" or not ast.get("allow_normal"):
            answer(cbid, "این گزینه در فرایند فعلی فعال نیست.")
            return True
        rows = [[b(EQUIPMENT_EMOJIS.get(cat, "🎒") + " " + cat,
                   "admin_gift_normal_cat:" + str(i))]
                for i, cat in enumerate(EQUIPMENT_CATEGORIES)]
        rows.append([b("⬅️ بازگشت", "admin_gift_back_items")])
        send(chat, "🎒 دسته تجهیزات عادی را انتخاب کن:", rows)
        answer(cbid)
        return True

    if data.startswith("admin_gift_normal_cat:"):
        ast = DB.setdefault("social_admin_state", {}).get(uid, {})
        if ast.get("type") != "gift_add_menu" or not ast.get("allow_normal"):
            answer(cbid, "فرایند ساخت کد فعال نیست.")
            return True
        try:
            ci = int(data.split(":", 1)[1])
            category = list(EQUIPMENT_CATEGORIES)[ci]
        except (ValueError, IndexError):
            answer(cbid, "دسته پیدا نشد.")
            return True
        rows = [[b(name, "admin_gift_normal_item:" + str(ci) + ":" + str(ii))]
                for ii, name in enumerate(EQUIPMENT_CATEGORIES[category])]
        rows.append([b("⬅️ بازگشت به دسته‌ها", "admin_gift_add_normal")])
        send(chat, "🎒 از دسته «" + category + "» تجهیز را انتخاب کن:", rows)
        answer(cbid)
        return True

    if data.startswith("admin_gift_normal_item:"):
        ast = DB.setdefault("social_admin_state", {}).get(uid, {})
        if ast.get("type") != "gift_add_menu" or not ast.get("allow_normal"):
            answer(cbid, "فرایند ساخت کد فعال نیست.")
            return True
        try:
            _, _, ci, ii = data.split(":")
            category = list(EQUIPMENT_CATEGORIES)[int(ci)]
            name = list(EQUIPMENT_CATEGORIES[category])[int(ii)]
        except (ValueError, IndexError):
            answer(cbid, "تجهیز پیدا نشد.")
            return True
        ast.update({"type": "gift_item_qty", "item_kind": "normal", "item_name": name})
        social_save()
        answer(cbid)
        send(chat, "🔢 تعداد «" + name + "» را برای هر نفر وارد کن:")
        return True

    if data == "admin_gift_add_vip":
        ast = DB.setdefault("social_admin_state", {}).get(uid, {})
        if ast.get("type") != "gift_add_menu" or not ast.get("allow_vip"):
            answer(cbid, "این گزینه در فرایند فعلی فعال نیست.")
            return True
        rows = [[b("✨ " + name, "admin_gift_vip_item:" + str(i))]
                for i, name in enumerate(VIP_STORE)]
        rows.append([b("⬅️ بازگشت", "admin_gift_back_items")])
        send(chat, "✨ تجهیز VIP را انتخاب کن:", rows)
        answer(cbid)
        return True

    if data.startswith("admin_gift_vip_item:"):
        ast = DB.setdefault("social_admin_state", {}).get(uid, {})
        if ast.get("type") != "gift_add_menu" or not ast.get("allow_vip"):
            answer(cbid, "فرایند ساخت کد فعال نیست.")
            return True
        try:
            name = list(VIP_STORE)[int(data.split(":", 1)[1])]
        except (ValueError, IndexError):
            answer(cbid, "تجهیز VIP پیدا نشد.")
            return True
        ast.update({"type": "gift_item_qty", "item_kind": "vip", "item_name": name})
        social_save()
        answer(cbid)
        send(chat, "🔢 تعداد «" + name + "» را برای هر نفر وارد کن:")
        return True

    if data == "admin_gift_back_items":
        ast = DB.setdefault("social_admin_state", {}).get(uid, {})
        if ast.get("type") not in ("gift_add_menu", "gift_item_qty"):
            answer(cbid, "فرایند ساخت کد فعال نیست.")
            return True
        ast["type"] = "gift_add_menu"
        ast.pop("item_name", None)
        ast.pop("item_kind", None)
        social_save()
        social_gift_add_menu(chat, ast)
        answer(cbid)
        return True

    if data == "admin_gift_finish_items":
        ast = DB.setdefault("social_admin_state", {}).get(uid, {})
        if ast.get("type") != "gift_add_menu":
            answer(cbid, "فرایند ساخت کد فعال نیست.")
            return True
        if not ast.get("coins") and not ast.get("equipment") and not ast.get("vip_equipment"):
            answer(cbid, "حداقل یک جایزه انتخاب کن.")
            return True
        ast["type"] = "gift_uses"
        social_save()
        answer(cbid)
        send(chat, "🔢 حداکثر چند بار کد قابل استفاده باشد؟")
        return True

    if data == "alliances":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return True
        answer(cbid)
        social_alliance_menu(chat, uid)
        return True

    if data == "alliance_create":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return True
        if social_alliance_of(uid):
            answer(cbid, "تو همین حالا عضو یک اتحاد هستی.")
            return True
        if int(p.get("coins", 0)) < 5000:
            answer(cbid, "برای ساخت اتحاد ۵۰۰۰ سکه لازم داری.")
            return True
        p["coins"] = int(p.get("coins", 0)) - 5000
        p["social_state"] = "alliance_name"
        social_save()
        answer(cbid)
        send(chat, "🏗 هزینه ۵۰۰۰ سکه پرداخت شد.\n\nنام یکتای اتحاد را بفرست:")
        return True

    if data == "alliance_join":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return True
        if p.get("alliance"):
            answer(cbid, "تو عضو یک اتحاد هستی.")
            return True
        p["social_state"] = "alliance_join"
        social_save()
        answer(cbid)
        send(chat, "🔑 کد دعوت اتحاد را ارسال کن:")
        return True

    if data in ("alliance_info", "alliance_members", "alliance_code"):
        a = social_alliance_of(uid)
        if not a:
            answer(cbid, "عضو اتحادی نیستی.")
            return True
        answer(cbid)
        if data == "alliance_info":
            send(chat, social_alliance_info(a))
        elif data == "alliance_members":
            lines = ["👥 اعضای اتحاد " + a["name"]]
            for member in a.get("members", []):
                mp = player(member)
                if mp:
                    lines.append("• " + str(mp.get("country", "کشور")))
            send(chat, "\n".join(lines))
        else:
            send(chat, "🔑 کد دعوت اتحاد:\n" + str(a["invite_code"]) +
                 "\n\nاین کد را برای دوستانت بفرست تا از بخش اتحادها وارد شوند.")
        return True

    if data == "alliance_bio":
        a = social_alliance_of(uid)
        if not a or str(a.get("leader")) != uid:
            answer(cbid, "فقط رهبر اتحاد می‌تواند بیوگرافی را تغییر دهد.")
            return True
        p["social_state"] = "alliance_bio_edit"
        social_save()
        answer(cbid)
        send(chat, "بیوگرافی جدید اتحاد را بفرست:")
        return True

    if data == "alliance_leave":
        a = social_alliance_of(uid)
        if not a:
            answer(cbid, "عضو اتحادی نیستی.")
            return True
        if str(a.get("leader")) == uid and len(a.get("members", [])) > 1:
            answer(cbid, "رهبر ابتدا باید اعضا را خارج کند یا رهبری را واگذار کند.")
            return True
        aid = str(p.get("alliance"))
        a["members"] = [m for m in a.get("members", []) if str(m) != uid]
        p["alliance"] = None
        if not a["members"]:
            DB["alliances"].pop(aid, None)
        social_save()
        answer(cbid, "از اتحاد خارج شدی.")
        social_alliance_menu(chat, uid)
        return True

    if data == "gift":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return True
        p["social_state"] = "gift"
        social_save()
        answer(cbid)
        social_gift_menu(chat)
        return True

    return False

# اتصال افزونه‌ها به توابع اصلی بدون حذف قابلیت‌های قبلی
_original_process_message = process_message
_original_process_callback = process_callback

def process_message(msg):
    if social_process_message(msg):
        return
    return _original_process_message(msg)

def process_callback(query):
    if social_process_callback(query):
        return
    return _original_process_callback(query)

# نمایش مرتب مشخصات کشور
def country_info(p):
    uid = next((u for u, item in DB.get("players", {}).items() if item is p), "")
    lines = [
        "🌍 مشخصات کشور",
        "━━━━━━━━━━━━━━",
        "🏳 نام: " + str(p.get("country", "نامشخص")),
        "🆔 آیدی عددی: " + str(uid),
        "💰 سکه: " + str(p.get("coins", 0)),
        "📈 درآمد روزانه: " + str(daily_income(p)),
        "😊 رضایت مردمی: " + str(p.get("happiness", 50)) + "%",
        "⭐ سطح: " + str(p.get("level", 1)),
        "",
        "🏭 کارخانه‌ها:"
    ]
    for key, title in (
        ("buildings", "کارخانه"),
        ("infra", "زیرساخت"),
        ("military_buildings", "ساختمان نظامی")
    ):
        if key == "infra":
            lines += ["", "🏗 زیرساخت‌ها:"]
        elif key == "military_buildings":
            lines += ["", "🏰 ساختمان‌های نظامی:"]
        values = p.get(key, {})
        values = {n: c for n, c in values.items() if c}
        lines += [f"• {n}: {c}" for n, c in values.items()] or ["• ندارد"]

    lines += ["", "🎒 تجهیزات عادی خریداری‌شده:"]
    equipment = p.get("equipment", {})
    normal = [f"• {n}: {c} عدد" for n, c in equipment.items() if c]
    lines += normal or ["• ندارد"]

    lines += ["", "✨ تجهیزات ویژه VIP:"]
    vip = p.get("vip_equipment", {})
    vip_lines = []
    for name, value in vip.items():
        count = vip_count(p, name)
        if count:
            vip_lines.append(f"• {name}: {count} عدد فعال")
    lines += vip_lines or ["• ندارد"]

    lines += ["", "🧪 فناوری‌ها:"]
    tech = p.get("technologies", {})
    if isinstance(tech, dict):
        tech_names = list(tech.keys())
    else:
        tech_names = list(tech or [])
    lines += ["• " + str(n) for n in tech_names] or ["• ندارد"]

    lines += ["", "🔬 تحقیقات در حال انجام:"]
    research = p.get("research", {})
    if research:
        for name, started in research.items():
            left = max(0, TECH_TIME - (int(time.time()) - int(started)))
            if left:
                lines.append(
                    f"• {name}: {left // 3600} ساعت و {(left % 3600) // 60} دقیقه"
                )
            else:
                lines.append("• " + name + ": آماده تکمیل")
    else:
        lines.append("• تحقیقی در حال انجام نیست")

    a = social_alliance_of(next((u for u, item in DB.get("players", {}).items() if item is p), ""))
    lines += ["", "🤝 اتحاد:"]
    lines.append("• " + str(a.get("name")) if a else "• عضو هیچ اتحادی نیست")
    return "\n".join(lines)

# پنل مدیریت کامل
def send_admin_panel(chat):
    social_admin_panel(chat)

# ================= END FATEHAN_SOCIAL_V1 =================




# ================= FATEHAN_STRAITS_V1 =================

STRAIT_PRICES = {
    "تنگه هرمز": 40000,
    "تنگه باب‌المندب": 40000,
    "تنگه مالاکا": 40000,
    "تنگه جبل‌الطارق": 40000,
    "تنگه بسفر": 40000,
    "تنگه داردانل": 40000,
    "تنگه دوور": 40000,
    "تنگه برینگ": 40000,
    "تنگه تایوان": 40000,
    "تنگه کره": 40000,
    "تنگه ماژلان": 40000,
    "تنگه دریک": 40000,
    "کانال موزامبیک": 40000,
    "تنگه لومبوک": 40000,
    "تنگه سوندا": 40000,
    "تنگه تورس": 40000,
    "کانال سوئز": 70000
}

def st_now():
    return fatehan_now()

def st_date():
    return st_now().strftime("%Y-%m-%d")

def st_db():
    DB.setdefault("straits", {})
    DB.setdefault("oil_state", {
        "date": "",
        "base": 100,
        "price": 100,
        "published_date": ""
    })
    for name in STRAIT_PRICES:
        DB["straits"].setdefault(name, {
            "owner": None,
            "closed": False,
            "last_close_date": "",
            "last_open_date": ""
        })
    return DB["straits"]

def st_owned(uid):
    return [
        name for name, item in st_db().items()
        if str(item.get("owner")) == str(uid)
    ]

def st_closed_count():
    return sum(1 for x in st_db().values() if x.get("closed"))

def st_oil_update():
    state = DB.setdefault("oil_state", {
        "date": "", "base": 100, "price": 100,
        "published_date": ""
    })
    today = st_date()
    closed = st_closed_count()

    state["price"] = round(
        float(state.get("base", 100)) * (1 + 0.15 * closed), 2
    )
    if state.get("date") != today:
        state["date"] = today
        state["base"] = 100
        state["price"] = round(100 * (1 + 0.15 * closed), 2)
        save()

    now = st_now()
    if now.hour >= 10 and state.get("published_date") != today:
        state["published_date"] = today
        state["price"] = round(
            float(state["base"]) * (1 + 0.15 * closed), 2
        )
        save()
        try:
            fatehan_publish_news(_FATEHAN_ECONOMY_AGENCY_KEY,
                "🛢 گزارش روزانه بازار نفت\n\n"
                "📅 تاریخ: " + today + "\n"
                "🛢 قیمت پایه نفت: 100 واحد\n"
                "📈 قیمت فعلی نفت: " + str(state["price"]) + " واحد\n"
                "🔒 تعداد آبراه‌های بسته: " + str(closed) + "\n"
                "📊 افزایش قیمت: " + str(closed * 15) + " درصد"
            )
        except Exception as e:
            print("Oil announcement error:", repr(e))

def st_daily_tick():
    st_oil_update()

def st_income(p):
    base = _st_original_income(p)
    uid = next(
        (u for u, x in DB.get("players", {}).items() if x is p),
        None
    )
    if uid is None:
        return base

    closed = st_closed_count()
    owned_closed = any(
        x.get("closed") and str(x.get("owner")) == str(uid)
        for x in st_db().values()
    )

    if owned_closed:
        return int(base * 3)

    reduction = min(0.70, closed * 0.10)
    return max(0, int(base * (1 - reduction)))

_st_original_income = daily_income
daily_income = st_income

def st_tag(p):
    if int(p.get("successful_attacks", 0)) >= 25:
        return "[ ابرقدرت ]"
    return ""

def st_name(p):
    return str(p.get("country", "کشور")) + (
        " " + st_tag(p) if st_tag(p) else ""
    )

def st_menu(chat, uid):
    owned = st_owned(uid)
    rows = [
        [b("🛒 خرید تنگه‌ها", "strait_shop")],
        [b("⚓ تنگه‌های من", "strait_mine")],
        [b("🛢 وضعیت بازار نفت", "strait_oil")],
        [b("⬅️ بازگشت", "home")]
    ]
    send(
        chat,
        "⚓ مدیریت تنگه‌ها\n\n"
        "تعداد تنگه‌های تحت مالکیت: " + str(len(owned)) + " از ۹",
        rows
    )

def st_shop(chat):
    rows = []
    for name, price in STRAIT_PRICES.items():
        item = st_db()[name]
        owner = item.get("owner")
        status = "🟢 آزاد" if not owner else "🔴 تحت مالکیت"
        rows.append([
            b(name + " | " + format(price, ",") + " تومان | " + status,
              "strait_item:" + name)
        ])
    rows.append([b("⬅️ بازگشت", "straits")])
    send(chat, "🛒 فروشگاه تنگه‌ها\n\nبرای مشاهده جزئیات انتخاب کن:", rows)

def st_item(chat, uid, name):
    if name not in STRAIT_PRICES:
        send(chat, "این تنگه وجود ندارد.")
        return
    item = st_db()[name]
    owner = item.get("owner")
    if owner:
        p = player(str(owner))
        owner_name = p.get("country", "کشور") if p else "نامشخص"
        status = "🔴 فروخته شده به " + owner_name
    else:
        status = "🟢 آزاد برای خرید"

    rows = []
    if not owner:
        rows.append([b("💳 درخواست خرید", "strait_buy:" + name)])
    rows.append([b("⬅️ بازگشت", "strait_shop")])
    send(
        chat,
        "⚓ " + name + "\n\n"
        "💰 قیمت: " + format(STRAIT_PRICES[name], ",") + " تومان\n"
        + status + "\n\n"
        "خرید پس از پرداخت و تأیید مدیر انجام می‌شود.",
        rows
    )

def st_leaderboard(chat, category):
    players = list(DB.get("players", {}).items())

    if category == "wealth":
        players.sort(
            key=lambda x: int(x[1].get("coins", 0)),
            reverse=True
        )
        title = "💰 برترین کشورها از نظر ثروت"
        score = lambda p: str(int(p.get("coins", 0))) + " سکه"

    elif category == "power":
        def power(item):
            uid, p = item
            total = 0
            for name, count in p.get("equipment", {}).items():
                total += attack_item_points(name) * int(count or 0)
            for name in VIP_STORE:
                total += attack_item_points(name) * vip_count(p, name)
            return total
        players.sort(key=power, reverse=True)
        title = "⚔️ برترین کشورها از نظر قدرت"
        score = lambda p: str(power((None, p))) + " امتیاز"

    else:
        players.sort(
            key=lambda x: int(x[1].get("successful_attacks", 0)),
            reverse=True
        )
        title = "🏆 برترین کشورها از نظر حمله موفق"
        score = lambda p: str(p.get("successful_attacks", 0)) + " حمله موفق"

    lines = [title, ""]
    for i, (uid, p) in enumerate(players[:10], 1):
        lines.append(
            str(i) + ". " + st_name(p) + "\n   " + score(p)
        )
    if len(players) == 0:
        lines.append("هنوز کشوری ثبت نشده است.")
    send(chat, "\n".join(lines), [
        [b("💰 ثروت", "top_wealth"),
         b("⚔️ قدرت", "top_power")],
        [b("🏆 حمله‌های موفق", "top_attacks")],
        [b("⬅️ بازگشت", "home")]
    ])

def st_admin_country_list(chat, name):
    rows = []
    for uid, p in DB.get("players", {}).items():
        rows.append([
            b(p.get("country", "کشور"), "st_admin_assign:" + str(uid) + ":" + name)
        ])
    rows.append([b("⬅️ بازگشت", "admin_straits")])
    send(chat, "کشور دریافت‌کننده " + name + " را انتخاب کن:", rows)

def st_admin_menu(chat):
    rows = []
    for name, item in st_db().items():
        owner = item.get("owner")
        status = "آزاد" if not owner else "مالک دارد"
        rows.append([b(name + " | " + status, "st_admin_manage:" + name)])
    rows.append([b("⬅️ بازگشت", "admin")])
    send(chat, "⚓ مدیریت تنگه‌ها\n\nیک تنگه را انتخاب کن:", rows)

def st_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = query.get("data", "")
    chat = query.get("message", {}).get("chat", {}).get("id")
    if not chat:
        return False

    p = player(uid)

    if data.startswith("admin_straits") or data.startswith("st_admin_"):
        if not admin(uid) or uid not in ADMIN_SESSIONS:
            answer(cbid, "ابتدا وارد پنل مدیریت شو.")
            return True

    if data == "straits":
        answer(cbid)
        st_menu(chat, uid)
        return True

    if data == "strait_shop":
        answer(cbid)
        st_shop(chat)
        return True

    if data.startswith("strait_item:"):
        answer(cbid)
        st_item(chat, uid, data.split(":", 1)[1])
        return True

    if data.startswith("strait_buy:"):
        name = data.split(":", 1)[1]
        if name not in STRAIT_PRICES:
            answer(cbid, "تنگه نامعتبر است.")
            return True
        if st_db()[name].get("owner"):
            answer(cbid, "این تنگه قبلاً خریداری شده است.")
            return True
        if len(st_owned(uid)) >= 9:
            answer(cbid, "هر کشور حداکثر ۹ تنگه می‌تواند داشته باشد.")
            return True
        answer(cbid)
        send(
            chat,
            "💳 درخواست خرید " + name + "\n\n"
            "قیمت: " + format(STRAIT_PRICES[name], ",") + " تومان\n"
            "برای پرداخت با مدیر بازی تماس بگیر:\n@amir_eaea\n\n"
            "پس از پرداخت، مدیر مالکیت را فعال می‌کند."
        )
        try:
            send(
                ADMIN_ID,
                "📥 درخواست خرید تنگه\n\n"
                "کشور: " + str(p.get("country", "نامشخص")) + "\n"
                "تنگه: " + name + "\n"
                "قیمت: " + format(STRAIT_PRICES[name], ",") + " تومان",
                [[b("✅ اختصاص تنگه", "st_admin_assign:" + uid + ":" + name)]]
            )
        except Exception as e:
            print("Strait request notification error:", repr(e))
        return True

    if data == "strait_mine":
        answer(cbid)
        owned = st_owned(uid)
        if not owned:
            send(chat, "هنوز تنگه‌ای خریداری نکرده‌ای.", [
                [b("🛒 فروشگاه", "strait_shop")],
                [b("⬅️ بازگشت", "straits")]
            ])
            return True
        rows = []
        for name in owned:
            item = st_db()[name]
            status = "🔴 بسته" if item.get("closed") else "🟢 باز"
            rows.append([b(name + " | " + status, "strait_control:" + name)])
        rows.append([b("⬅️ بازگشت", "straits")])
        send(chat, "⚓ تنگه‌های تحت مالکیت تو:", rows)
        return True

    if data.startswith("strait_control:"):
        name = data.split(":", 1)[1]
        item = st_db().get(name)
        if not item or str(item.get("owner")) != uid:
            answer(cbid, "این تنگه متعلق به تو نیست.")
            return True
        answer(cbid)
        if item.get("closed"):
            action = "باز کردن"
            callback = "strait_open:" + name
        else:
            action = "بستن"
            callback = "strait_close:" + name
        send(chat, name + "\n\nوضعیت: " +
             ("بسته" if item.get("closed") else "باز"), [
            [b("🔒/🔓 " + action, callback)],
            [b("⬅️ بازگشت", "strait_mine")]
        ])
        return True

    if data.startswith("strait_close:") or data.startswith("strait_open:"):
        action, name = data.split(":", 1)
        item = st_db().get(name)
        if not item or str(item.get("owner")) != uid:
            answer(cbid, "مالک این تنگه نیستی.")
            return True
        today = st_date()
        
        if action == "strait_close":
            try:
                strait_news = (
                    "🚨 اطلاعیه مهم بازی جنگ جهانی فاتحان\n\n"
                    "🔒 یک تنگه بسته شد!\n"
                    "⚓ نام تنگه: " + name + "\n"
                    "🏳️ کشور مالک: "
                    + str(p.get("country", "نامشخص")) + "\n"
                    "🛢 قیمت فعلی نفت: "
                    + str(DB["oil_state"]["price"]) + " واحد"
                )
                fatehan_publish_news("fatehan", strait_news)

            except Exception as e:
                print("Strait channel announcement error:", repr(e))


        answer(cbid, message)
        send(chat, message + "\n🛢 قیمت فعلی نفت: " +
             str(DB["oil_state"]["price"]))
        return True

    if data == "strait_oil":
        st_oil_update()
        answer(cbid)
        state = DB["oil_state"]
        send(chat, "🛢 بازار نفت\n\n"
             "💰 قیمت پایه: " + str(state["base"]) + "\n"
             "📈 قیمت فعلی: " + str(state["price"]) + "\n"
             "🔒 تنگه‌های بسته: " + str(st_closed_count()))
        return True

    if data.startswith("top_"):
        category = data[4:]
        if category not in ("wealth", "power", "attacks"):
            return False
        answer(cbid)
        st_leaderboard(chat, category)
        return True

    if data == "admin_straits":
        answer(cbid)
        st_admin_menu(chat)
        return True

    if data.startswith("st_admin_manage:"):
        name = data.split(":", 1)[1]
        item = st_db().get(name)
        if not item:
            answer(cbid, "تنگه پیدا نشد.")
            return True
        answer(cbid)
        if item.get("owner"):
            owner = player(str(item["owner"]))
            owner_name = owner.get("country", "کشور") if owner else "نامشخص"
            send(chat, name + "\nمالک فعلی: " + owner_name, [
                [b("❌ آزادسازی تنگه", "st_admin_release:" + name)],
                [b("⬅️ بازگشت", "admin_straits")]
            ])
        else:
            st_admin_country_list(chat, name)
        return True

    if data.startswith("st_admin_assign:"):
        parts = data.split(":", 2)
        if len(parts) != 3:
            answer(cbid, "درخواست نامعتبر.")
            return True
        target, name = parts[1], parts[2]
        tp = player(target)
        item = st_db().get(name)
        if not tp or not item:
            answer(cbid, "کشور یا تنگه پیدا نشد.")
            return True
        if item.get("owner"):
            answer(cbid, "این تنگه قبلاً اختصاص داده شده.")
            return True
        if len(st_owned(target)) >= 9:
            answer(cbid, "این کشور به سقف ۹ تنگه رسیده است.")
            return True
        item["owner"] = target
        item["closed"] = False
        save()
        answer(cbid, "تنگه اختصاص داده شد.")
        send(target, "🎉 تنگه " + name + " به کشور تو اختصاص داده شد.")
        return True

    if data.startswith("st_admin_release:"):
        name = data.split(":", 1)[1]
        item = st_db().get(name)
        if not item:
            answer(cbid, "تنگه پیدا نشد.")
            return True
        owner = item.get("owner")
        item["owner"] = None
        item["closed"] = False
        save()
        answer(cbid, "تنگه آزاد شد.")
        if owner:
            send(str(owner), "⚠️ مالکیت تنگه " + name + " توسط مدیر لغو شد.")
        st_admin_menu(chat)
        return True

    return False

# اتصال به منوی اصلی و توابع موجود
_st_old_menu = main_menu
def main_menu(uid=None):
    rows = _st_old_menu(uid)
    rows.insert(-1 if rows and admin(uid) else len(rows),
                [b("⚓ تنگه‌ها", "straits"),
                 b("🏆 برترین‌ها", "top_wealth")])
    return rows

_st_old_admin_panel = send_admin_panel
def send_admin_panel(chat):
    _st_old_admin_panel(chat)
    send(chat, "⚓ مدیریت تنگه‌ها", [
        [b("⚓ مدیریت مالکیت تنگه‌ها", "admin_straits")]
    ])

_st_old_callback = process_callback
def process_callback(query):
    if st_callback(query):
        return
    return _st_old_callback(query)

# عنوان ابرقدرت در مشخصات کشور
_st_old_country_info = country_info
def country_info(p):
    result = _st_old_country_info(p)
    tag = st_tag(p)
    if tag:
        result = result.replace(
            str(p.get("country", "نامشخص")),
            st_name(p), 1
        )
    if "successful_attacks" not in p:
        p["successful_attacks"] = 0
    result += "\n⚔️ حمله‌های موفق: " + str(p["successful_attacks"])
    if tag:
        result += "\n👑 عنوان: [ ابرقدرت ]"
    return result

# ================= END FATEHAN_STRAITS_V1 =================


def main():
    print("Fatehan bot is starting...")
    print("Waiting for Bale messages...")

    offset = None

    while True:
        try:
            params = {"timeout": 25}
            if offset is not None:
                params["offset"] = offset

            st_daily_tick()
            updates = api("getUpdates", params=params)

            for update in updates:
                offset = update["update_id"] + 1

                if "message" in update:
                    process_message(update["message"])

                elif "callback_query" in update:
                    process_callback(update["callback_query"])

        except KeyboardInterrupt:
            print("Bot stopped.")
            break

        except Exception as e:
            print("Connection error:", repr(e))
            time.sleep(5)




# ================= PRESIDENCY_V1 =================

_pres_old_menu = main_menu
def main_menu(uid=None):
    rows = _pres_old_menu(uid)
    rows.insert(2, [b("🏛️ ریاست جمهوری", "presidency")])
    return rows

_pres_old_income = daily_income
# FATEHAN_BUILDING_DAMAGE_V1
def _fatehan_apply_building_damage(defender, has_defense=False):
    import random

    buildings = defender.setdefault("buildings", {})
    health = defender.setdefault("building_health", {})

    candidates = []
    for name, count in buildings.items():
        try:
            count = int(count)
        except Exception:
            count = 0
        if count > 0 and name in ECONOMY:
            candidates.append(str(name))

    # واحدهای مسکونی، دارایی مستقل و قابل ثبت در بازی هستند.
    candidates.append("واحدهای مسکونی")

    available = [
        name for name in candidates
        if int(health.get(name, 100) or 0) > 0
    ]

    if not available:
        return []

    number = 1 if has_defense else min(2, len(available))
    chosen = random.sample(available, min(number, len(available)))
    losses = []

    for name in chosen:
        old_health = max(0, min(100, int(health.get(name, 100) or 0)))
        damage = random.randint(5, 12) if has_defense else random.randint(12, 25)
        new_health = max(0, old_health - damage)
        health[name] = new_health

        if new_health == 0:
            status = "از کار افتاده"
        else:
            status = "سلامت باقی‌مانده: " + str(new_health) + "٪"

        losses.append(
            name + "؛ کاهش سلامت " + str(old_health - new_health)
            + "٪؛ " + status
        )

    return losses


def _fatehan_building_income_factor(p):
    buildings = p.get("buildings", {})
    health = p.get("building_health", {})
    total = 0.0
    actual = 0.0

    for name, count in buildings.items():
        if name not in ECONOMY:
            continue
        try:
            count = max(0, int(count))
            value = float(ECONOMY[name][1]) * count
            hp = max(0, min(100, int(health.get(name, 100) or 0)))
        except Exception:
            continue

        total += value
        actual += value * hp / 100

    if total <= 0:
        return 1.0

    return max(0.0, min(1.0, actual / total))


def daily_income(p):
    base = _pres_old_income(p)
    tax = max(0, min(30, int(p.get("tax_rate", 0))))
    return int(base * (1 + tax / 100) * _fatehan_building_income_factor(p))

_pres_old_country_info = country_info
def country_info(p):
    result = _pres_old_country_info(p)
    result += (
        "\n🏛️ مالیات: " + str(p.get("tax_rate", 0)) + "%"
        + "\n⚠️ خطر کشور: " + str(p.get("risk", 50)) + "%"
        + "\n🚨 حکومت نظامی: "
        + ("فعال" if p.get("martial_law") else "غیرفعال")
    )
    return result

def presidency_panel(chat, p):
    tax = int(p.get("tax_rate", 0))
    risk = int(p.get("risk", 50))
    martial = p.get("martial_law", False)

    rows = [
        [b("📈 افزایش مالیات", "pres_tax_menu")]
    ]

    if martial:
        rows.append([b("🔓 لغو حکومت نظامی", "pres_cancel_martial")])
    else:
        rows.append([b("🚨 اعلام حکومت نظامی", "pres_martial")])

    rows.append([b("⬅️ بازگشت", "pres_back")])

    send(
        chat,
        "🏛️ ریاست جمهوری\n"
        "━━━━━━━━━━━━━━\n"
        "💰 مالیات فعلی: " + str(tax) + "%\n"
        "📈 درآمد روزانه: " + format(daily_income(p), ",") + " سکه\n"
        "😊 رضایت مردم: " + str(p.get("happiness", 50)) + "%\n"
        "⚠️ خطر کشور: " + str(risk) + "%\n"
        "🚨 حکومت نظامی: " + ("فعال" if martial else "غیرفعال"),
        rows
    )

def presidency_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = query.get("data", "")
    chat = query.get("message", {}).get("chat", {}).get("id")
    p = player(uid)

    if data not in ("presidency", "pres_tax_menu", "pres_martial",
                    "pres_cancel_martial", "pres_back") and not data.startswith("pres_tax:"):
        return False

    if not chat or not p or not p.get("country"):
        answer(cbid, "ابتدا کشور بساز.")
        return True

    if data == "presidency":
        answer(cbid)
        presidency_panel(chat, p)
        return True

    if data == "pres_back":
        answer(cbid)
        home(chat)
        return True

    if data == "pres_tax_menu":
        answer(cbid)
        current = int(p.get("tax_rate", 0))
        rows = []
        for rate in (5, 10, 15, 20, 25, 30):
            rows.append([b(
                str(rate) + "% مالیات",
                "pres_tax:" + str(rate)
            )])
        rows.append([b("⬅️ بازگشت", "presidency")])
        send(
            chat,
            "💰 میزان مالیات را انتخاب کن.\n"
            "مالیات بیشتر، درآمد روزانه را افزایش می‌دهد؛ "
            "اما رضایت مردم را کاهش می‌دهد.\n"
            "مالیات فعلی: " + str(current) + "%",
            rows
        )
        return True

    if data.startswith("pres_tax:"):
        try:
            rate = int(data.split(":", 1)[1])
        except ValueError:
            answer(cbid, "مقدار مالیات نامعتبر است.")
            return True

        if rate not in (5, 10, 15, 20, 25, 30):
            answer(cbid, "مقدار مالیات نامعتبر است.")
            return True

        old = int(p.get("tax_rate", 0))
        if rate > old:
            loss = ((rate - old) // 5) * 2
            p["happiness"] = max(
                0, int(p.get("happiness", 50)) - loss
            )
        elif rate < old:
            gain = ((old - rate) // 5)
            p["happiness"] = min(
                100, int(p.get("happiness", 50)) + gain
            )

        p["tax_rate"] = rate
        save()
        answer(cbid, "مالیات تغییر کرد.")
        presidency_panel(chat, p)
        return True

    if data == "pres_cancel_martial":
        if not p.get("martial_law"):
            answer(cbid, "حکومت نظامی فعال نیست.")
            presidency_panel(chat, p)
            return True

        p["martial_law"] = False
        save()
        answer(cbid, "حکومت نظامی لغو شد.")
        presidency_panel(chat, p)
        return True

    if data == "pres_martial":
        if p.get("martial_law"):
            answer(cbid, "حکومت نظامی هم‌اکنون فعال است.")
            presidency_panel(chat, p)
            return True

        p["martial_law"] = True
        p["risk"] = max(0, int(p.get("risk", 50)) - 20)
        p["happiness"] = max(0, int(p.get("happiness", 50)) - 10)
        save()
        answer(cbid, "حکومت نظامی اعلام شد.")
        presidency_panel(chat, p)
        return True

    return False

_pres_old_callback = process_callback
def process_callback(query):
    if presidency_callback(query):
        return
    return _pres_old_callback(query)

# ================= END PRESIDENCY_V1 =================



# ================= FATEHAN_HOME_SUMMARY_REPLACE_V1 =================

_home_before_summary_replace = home

def home(chat, text="🏰 جنگ جهانی فاتحان"):
    uid = str(chat)
    p = DB.get("players", {}).get(uid)

    if not p or not p.get("country"):
        return _home_before_summary_replace(chat, text)

    def safe_int(value):
        try:
            return int(value or 0)
        except (TypeError, ValueError):
            return 0

    buildings = sum(
        safe_int(v) for v in p.get("buildings", {}).values()
    )
    infra = sum(
        safe_int(v) for v in p.get("infra", {}).values()
    )
    military = sum(
        safe_int(v) for v in p.get("military_buildings", {}).values()
    )
    equipment = sum(
        safe_int(v) for v in p.get("equipment", {}).values()
    )
    vip_equipment = sum(
        safe_int(v) for v in p.get("vip_equipment", {}).values()
    )

    summary = (
        "🌍 کشور: " + str(p.get("country", "نامشخص")) + "\n"
        "🆔 آیدی عددی: " + uid + "\n"
        "━━━━━━━━━━━━━━\n"
        "💰 موجودی: " + format(safe_int(p.get("coins")), ",") + " سکه\n"
        "📈 درآمد روزانه: " + format(safe_int(daily_income(p)), ",") + " سکه\n"
        "⭐ سطح: " + str(p.get("level", 1)) + "\n"
        "😊 رضایت مردم: " + str(p.get("happiness", 50)) + "%\n"
        "🏭 کارخانه‌ها: " + str(buildings) + "\n"
        "🏗 زیرساخت‌ها: " + str(infra) + "\n"
        "🏰 ساختمان‌های نظامی: " + str(military) + "\n"
        "🎒 تجهیزات عادی: " + str(equipment) + "\n"
        "✨ تجهیزات VIP: " + str(vip_equipment) + "\n"
        "⚔️ حمله‌های موفق: " + str(safe_int(p.get("successful_attacks")))
    )

    return _home_before_summary_replace(chat, summary)

# ================= END FATEHAN_HOME_SUMMARY_REPLACE_V1 =================



# =============== FATEHAN_AUTO_BATTLE_NEWS_V1 ===============


# ===== FATEHAN_NEWS_IMAGE_PDF_SUPPORT_V1 =====
def _fatehan_send_battle_news(report):
    import mimetypes

    image_path = "/app/data/news_images/fatehan.png"

    # بررسی وجود تصویر اصلی
    if not os.path.isfile(image_path):
        print("FATEHAN NEWS IMAGE MISSING:", image_path)
        return send(GAME_CHANNEL, report)

    try:
        with open(image_path, "rb") as f:
            file_bytes = f.read()

        if not file_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("Invalid FATEHAN NEWS PNG image")

        boundary = "----FatehanNews" + secrets.token_hex(12)

        parts = []

        def add_field(name, value):
            parts.append(
                ("--" + boundary + "\r\n").encode()
                + (
                    'Content-Disposition: form-data; name="'
                    + name + '"\r\n\r\n'
                    + str(value) + "\r\n"
                ).encode("utf-8")
            )

        add_field("chat_id", GAME_CHANNEL)
        add_field("caption", "🚨 خبر فوری | جنگ جهانی فاتحان")

        parts.append(
            ("--" + boundary + "\r\n").encode()
            + (
                'Content-Disposition: form-data; name="photo"; '
                'filename="fatehan.png"\r\n'
                "Content-Type: image/png\r\n\r\n"
            ).encode()
            + file_bytes
            + b"\r\n"
        )

        body = (
            b"".join(parts)
            + ("--" + boundary + "--\r\n").encode()
        )

        request = urllib.request.Request(
            BASE + "sendPhoto",
            data=body,
            headers={
                "Content-Type":
                "multipart/form-data; boundary=" + boundary
            }
        )

        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(
                response.read().decode("utf-8")
            )

        if not result.get("ok"):
            raise RuntimeError(result)

        print("FATEHAN NEWS IMAGE SENT SUCCESSFULLY")

        # ارسال متن کامل گزارش پس از تصویر
        text_result = send(GAME_CHANNEL, report)

        print("FATEHAN NEWS REPORT SENT SUCCESSFULLY")

        return text_result

    except Exception as image_error:
        print(
            "FATEHAN NEWS IMAGE ERROR:",
            repr(image_error)
        )

        # در صورت شکست تصویر، گزارش متنی را امتحان کن
        try:
            result = send(GAME_CHANNEL, report)
            print("FATEHAN NEWS TEXT FALLBACK SENT")
            return result

        except Exception as text_error:
            print(
                "FATEHAN NEWS TEXT ERROR:",
                repr(text_error)
            )
            raise RuntimeError(
                "FATEHAN NEWS DELIVERY FAILED"
            ) from text_error

# ===== END FATEHAN_NEWS_IMAGE_PDF_SUPPORT_V1 =====


_fatehan_old_attack_execute_news = attack_execute

def _fatehan_news_number(value):
    try:
        return str(int(value)).translate(
            str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
        )
    except Exception:
        return str(value)

def _fatehan_news_city(country):
    for key in ("capital_city", "capital", "city"):
        value = country.get(key)
        if value:
            return str(value)

    cities = country.get("cities", [])
    if cities:
        first = cities[0]
        if isinstance(first, dict):
            return str(first.get("name", "پایتخت"))
        return str(first)

    return "پایتخت کشور"

def _fatehan_news_defenses(country):
    result = []
    defense_items = EQUIPMENT_CATEGORIES.get("پدافندی", {})
    inventory = country.get("equipment", {})

    for name in defense_items:
        try:
            count = int(inventory.get(name, 0) or 0)
        except Exception:
            count = 0

        if count > 0:
            result.append(
                name + ": " + _fatehan_news_number(count) + " عدد"
            )

    return result

def attack_execute(chat, uid):
    attacker = player(str(uid))
    if not attacker:
        return _fatehan_old_attack_execute_news(chat, uid)

    state = attacker.get("attack_state", {})
    target_uid = str(state.get("target", ""))
    defender = player(target_uid)

    if not defender or not target_uid:
        return _fatehan_old_attack_execute_news(chat, uid)

    selected = dict(state.get("selected", {}))
    if not selected:
        return _fatehan_old_attack_execute_news(chat, uid)

    old_success = int(attacker.get("successful_attacks", 0) or 0)
    old_coins = int(attacker.get("coins", 0) or 0)

    attacker_name = str(attacker.get("country", "نامشخص"))
    defender_name = str(defender.get("country", "نامشخص"))
    city_name = _fatehan_news_city(defender)

    defenses = _fatehan_news_defenses(defender)

    # اجرای همان سیستم حمله قبلی، بدون تغییر قوانین بازی
    _fatehan_old_attack_execute_news(chat, uid)

    # اگر حمله واقعاً اجرا نشده باشد، خبری منتشر نمی‌شود.
    if attacker.get("attack_state") is not None:
        return

    new_success = int(attacker.get("successful_attacks", 0) or 0)
    success = new_success > old_success
    # سیستم جان کشورها؛ فقط حمله موفق جان کم می‌کند.
    life_before = max(0, int(defender.get("country_life", 500000) or 0))
    life_lost = min(10000, life_before) if success else 0
    life_after = max(0, life_before - life_lost)
    defender["country_life"] = life_after
    if success:
        save()
    # خسارت اقتصادی بازی؛ فقط پس از حمله موفق
    building_losses = (
        _fatehan_apply_building_damage(defender, bool(defenses))
        if success else []
    )
    building_loss_text = (
        "\\n".join("• " + item for item in building_losses)
        if building_losses else "خسارت ساختمانی ثبت نشد"
    )


    loot = max(
        0,
        int(attacker.get("coins", 0) or 0) - old_coins
    )

    used_items = []
    for name, amount in selected.items():
        try:
            count = int(amount)
        except Exception:
            count = 0

        if count > 0:
            used_items.append(
                "• " + str(name) + ": " +
                _fatehan_news_number(count) + " عدد"
            )

    used_text = "\n".join(used_items) if used_items else "• ثبت نشده"

    defense_text = (
        "\n".join("• " + item for item in defenses)
        if defenses else "• سامانه دفاعی ثبت‌شده‌ای موجود نبود"
    )

    if success:
        status = "🟢 حمله موفق"
        ending = "✌️ نتیجه: پیروزی کشور مهاجم"
        opening = (
            "ستون‌هایی از دود در محدوده " + city_name +
            " گزارش شد.\n"
        )
    else:
        status = "🔴 حمله ناموفق"
        ending = "🛡 نتیجه: دفاع کشور مقصد موفق بود"
        opening = (
            "سامانه‌های دفاعی کشور " + defender_name +
            " مانع موفقیت حمله شدند.\n"
        )

    # اشاره به نوع تجهیزات انتخاب‌شده، فقط در صورت استفاده واقعی
    selected_names = " ".join(str(x) for x in selected.keys())
    if "پهپاد" in selected_names or "موشک" in selected_names:
        equipment_note = (
            "در این رقابت از تجهیزات موشکی یا پهپادی انتخاب‌شده "
            "در بازی استفاده شد.\n"
        )
    else:
        equipment_note = (
            "تجهیزات انتخاب‌شده در رقابت بازی به کار گرفته شدند.\n"
        )

    loot_text = (
        _fatehan_news_number(loot) + " سکه"
        if loot > 0 else "غنیمتی منتقل نشد"
    )

    report = (
        "🚨 کشور «" + defender_name + "» مورد حمله قرار گرفت!\n\n"
        + opening
        + equipment_note
        + "━━━━━━━━━━━━━━━━━━\n"
        + "⚔️ کشور مهاجم: " + attacker_name + "\n"
        + status + "\n"
        + "━━━━━━━━━━━━━━━━━━\n"
        + "🪖 تجهیزات مصرف‌شده مهاجم:\n"
        + used_text + "\n\n"
        + "🛡 سامانه‌های دفاعی مدافع:\n"
        + defense_text + "\n\n"
        + "💰 غنیمت: " + loot_text + "\n"
        + "🏭 خسارت ساختمان‌ها:\\n"
        + building_loss_text + "\\n"

        + "━━━━━━━━━━━━━━━━━━\n"
        + ending
    )

    report += (
        "\\n\\n❤️ جان ازدست‌رفته کشور مدافع: "
        + format(life_lost, ",")
        + "\\n💚 جان باقی‌مانده کشور مدافع: "
        + format(life_after, ",")
    )

    try:
        _fatehan_send_battle_news(report)
        print("Battle news published:", attacker_name, defender_name)
    except Exception as e:
        print("Battle news error:", repr(e))

    # اطلاع‌رسانی خصوصی به هر دو بازیکن
    life_private = (
        "❤️ گزارش وضعیت جان کشور\\n"
        "━━━━━━━━━━━━━━━━━━\\n"
        "🌍 کشور مدافع: " + defender_name + "\\n"
        "📉 جان ازدست‌رفته: " + format(life_lost, ",") + "\\n"
        "💚 جان باقی‌مانده: " + format(life_after, ",") + "\\n"
        "━━━━━━━━━━━━━━━━━━\\n"
        "⚔️ جنگ جهانی فاتحان"
    )
    try:
        send(str(uid), life_private)
    except Exception as error:
        print("Attacker life notification error:", repr(error))
    try:
        send(target_uid, life_private)
    except Exception as error:
        print("Defender life notification error:", repr(error))

    # حذف کشور در صورت رسیدن جان به صفر و ثبت مهلت دو ساعته
    if success and life_after <= 0:
        now = int(time.time())
        resets = DB.setdefault("country_defeat_resets", {})
        resets[target_uid] = {
            "reset_at": now + 7200,
            "country": defender_name
        }
        history = DB.setdefault("defeated_country_history", [])
        history.append({
            "uid": target_uid,
            "country": defender_name,
            "defeated_at": now
        })
        del history[:-2000]
        DB.setdefault("players", {}).pop(target_uid, None)
        save()
        try:
            send(
                target_uid,
                "💥 کشور شما در بازی شکست خورد و از بازی حذف شد.\\n"
                "⏳ پس از دو ساعت می‌توانی با دستور /start "
                "دوباره کشور جدید بسازی."
            )
        except Exception as error:
            print("Defeat notification error:", repr(error))
        try:
            send(
                str(uid),
                "🏆 کشور «" + defender_name
                + "» شکست خورد و از بازی حذف شد."
            )
        except Exception as error:
            print("Attacker victory notification error:", repr(error))


# =============== END FATEHAN_AUTO_BATTLE_NEWS_V1 ===============


# ================= FATEHAN_HOME_COUNTRY_SUMMARY_V1 =================

_fatehan_home_original = home

def home(chat, text="🏰 جنگ جهانی فاتحان"):
    uid = next(
        (
            str(user_id)
            for user_id, data in DB.get("players", {}).items()
            if str(user_id) == str(chat)
        ),
        str(chat)
    )

    p = DB.get("players", {}).get(uid)

    if not p or not p.get("country"):
        return _fatehan_home_original(chat, text)

    def number(value):
        try:
            return int(value or 0)
        except (TypeError, ValueError):
            return 0

    buildings = sum(
        number(v) for v in p.get("buildings", {}).values()
    )
    infrastructure = sum(
        number(v) for v in p.get("infra", {}).values()
    )
    military = sum(
        number(v) for v in p.get("military_buildings", {}).values()
    )
    normal_equipment = sum(
        number(v) for v in p.get("equipment", {}).values()
    )
    vip_equipment = sum(
        number(v) for v in p.get("vip_equipment", {}).values()
    )

    summary = (
        "🌍 خلاصه وضعیت کشور\n"
        "━━━━━━━━━━━━━━\n"
        "🏳 نام کشور: " + str(p.get("country", "نامشخص")) + "\n"
        "🆔 آیدی عددی: " + uid + "\n"
        "💰 خزانه: " + format(number(p.get("coins")), ",") + " سکه\n"
        "📈 درآمد روزانه: " + format(number(daily_income(p)), ",") + " سکه\n"
        "⭐ سطح کشور: " + str(p.get("level", 1)) + "\n"
        "😊 رضایت مردم: " + str(p.get("happiness", 50)) + "%\n"
        "🏭 کارخانه‌ها: " + str(buildings) + "\n"
        "🏗 زیرساخت‌ها: " + str(infrastructure) + "\n"
        "🏰 ساختمان‌های نظامی: " + str(military) + "\n"
        "🎒 تجهیزات عادی: " + str(normal_equipment) + "\n"
        "✨ تجهیزات VIP: " + str(vip_equipment) + "\n"
        "⚔️ حمله‌های موفق: " + str(number(p.get("successful_attacks")))
    )

    return _fatehan_home_original(
        chat,
        summary + "\n\n" + str(text)
    )

# ================= END FATEHAN_HOME_COUNTRY_SUMMARY_V1 =================



# ===== FATEHAN SANCTIONS SYSTEM V1 =====
import time as _san_time

SANCTION_PRICE_TOMAN = 45000
SANCTION_DAYS = 10
SANCTION_CHANNEL = "@akhbar_world_war_fatehan"

def san_db():
    return DB.setdefault("sanctions_system", {
        "unlocked": {},
        "requests": {},
        "active": {},
        "history": [],
        "world_prices": {
            "نفت": 100, "گاز": 100, "فولاد": 100,
            "طلا": 100, "محصولات کشاورزی": 100
        },
        "reminders": {}
    })

def san_country(uid):
    p = DB.get("players", {}).get(str(uid))
    return str(p.get("country", "کشور بدون نام")) if p else "کشور ناشناخته"

def san_news(text):
    try:
        send(SANCTION_CHANNEL, text)
    except Exception as e:
        print("Sanctions channel error:", repr(e))

def san_resource_profile(p):
    buildings = p.get("buildings", {}) or {}
    profile = {"نفت": 0, "گاز": 0, "فولاد": 0,
               "طلا": 0, "محصولات کشاورزی": 0}
    mapping = {
        "نفت": ("نفت", "پالایشگاه", "oil"),
        "گاز": ("گاز", "gas"),
        "فولاد": ("فولاد", "steel"),
        "طلا": ("طلا", "معدن طلا", "gold"),
        "محصولات کشاورزی": ("کشاورزی", "مزرعه", "گندم", "محصولات غذایی")
    }
    for building, count in buildings.items():
        name = str(building).lower()
        for resource, words in mapping.items():
            if any(w.lower() in name for w in words):
                try:
                    profile[resource] += max(0, int(count))
                except Exception:
                    pass
    return profile

def san_price_impact(target):
    db = san_db()
    prices = db.setdefault("world_prices", {})
    profile = san_resource_profile(target)
    changes = []
    for resource, amount in profile.items():
        if amount > 0:
            # هر واحد تولید/زیرساخت مرتبط، شاخص جهانی آن کالا را بالا می‌برد.
            rise = min(30, amount * 5)
            prices[resource] = min(500, int(prices.get(resource, 100)) + rise)
            changes.append(f"{resource}: +{rise}%")
    if not changes:
        return "منابع صادراتی شناسایی‌شده‌ای در ساختمان‌های این کشور ثبت نشده است."
    return "افزایش شاخص قیمت جهانی: " + "، ".join(changes)

def san_panel(chat, p):
    uid = str(chat)
    db = san_db()
    unlocked = bool(db["unlocked"].get(uid))
    active = db["active"].get(uid, [])
    rows = []
    if not unlocked:
        rows.append([b("💳 خرید قابلیت تحریم | ۴۵٬۰۰۰ تومان", "san_buy")])
        text = (
            "🌐 دیپلماسی و تحریم\n\n"
            "برای استفاده از سیستم تحریم، ابتدا قابلیت آن را با هزینه "
            "۴۵٬۰۰۰ تومان خریداری کن.\n"
            "فعال‌سازی پس از بررسی و تأیید مدیر انجام می‌شود."
        )
    else:
        rows.append([b("🚫 اعمال تحریم علیه کشور", "san_choose_target")])
        for item in active:
            rows.append([b("📋 تمدید/لغو تحریم: " + str(item.get("target_name","کشور")),
                           "san_manage:" + str(item.get("target_uid","")))])
        text = "🌐 مدیریت تحریم‌های کشور\n\nقابلیت تحریم برای کشور تو فعال است."
    rows.append([b("⬅️ بازگشت به ریاست جمهوری", "presidency")])
    send(chat, text, rows)

def san_admin_requests(chat):
    db = san_db()
    rows = []
    for uid, req in db["requests"].items():
        if req.get("status") == "pending":
            rows.append([b("✅ تأیید خرید " + san_country(uid), "san_approve:" + str(uid))])
            rows.append([b("❌ رد درخواست " + san_country(uid), "san_reject:" + str(uid))])
    rows.append([b("⬅️ پنل مدیریت", "home")])
    send(chat, "🧾 درخواست‌های خرید قابلیت تحریم:", rows)

def san_start_target(chat, uid):
    db = san_db()
    if not db["unlocked"].get(str(uid)):
        send(chat, "ابتدا باید قابلیت تحریم را خریداری و فعال کنی.")
        return
    rows = []
    for target_uid, target in DB.get("players", {}).items():
        if str(target_uid) == str(uid) or not target.get("country"):
            continue
        already = any(
            str(x.get("target_uid")) == str(target_uid)
            for x in db["active"].get(str(uid), [])
        )
        if not already:
            rows.append([b("🌍 " + str(target.get("country")), "san_apply:" + str(target_uid))])
    rows.append([b("⬅️ بازگشت", "san_open")])
    send(chat, "کشور موردنظر برای تحریم را انتخاب کن:", rows)

def san_apply(uid, target_uid, chat):
    db = san_db()
    uid, target_uid = str(uid), str(target_uid)
    if not db["unlocked"].get(uid):
        send(chat, "قابلیت تحریم برای کشور تو فعال نیست.")
        return
    if uid == target_uid or target_uid not in DB.get("players", {}):
        send(chat, "کشور مقصد معتبر نیست.")
        return
    if any(str(x.get("target_uid")) == target_uid for x in db["active"].get(uid, [])):
        send(chat, "این کشور از قبل در فهرست تحریم‌های تو قرار دارد.")
        return
    target = DB["players"][target_uid]
    now = int(_san_time.time())
    entry = {
        "target_uid": target_uid,
        "target_name": str(target.get("country", "کشور")),
        "by_uid": uid,
        "started": now,
        "expires": now + SANCTION_DAYS * 86400,
        "reminded": False
    }
    db["active"].setdefault(uid, []).append(entry)
    impact = san_price_impact(target)
    db["history"].append({
        "action": "imposed", "by": uid, "target": target_uid, "time": now
    })
    save()
    news = (
        "🚨 خبر فوری دیپلماسی\n\n"
        f"کشور «{san_country(uid)}» کشور «{entry['target_name']}» را تحریم کرد.\n"
        "📉 سود اقتصادی کشور هدف ۵۰ درصد کاهش یافت.\n"
        "🚢 تجارت کشور هدف با اختلال مواجه شد.\n"
        f"📊 {impact}\n"
        "⏳ مدت اعتبار: ۱۰ روز؛ تمدید لازم است."
    )
    san_news(news)
    send(chat, "✅ تحریم ثبت و اعمال شد.\n\n" + impact)

def san_manage(chat, uid, target_uid):
    db = san_db()
    entry = next((x for x in db["active"].get(str(uid), [])
                  if str(x.get("target_uid")) == str(target_uid)), None)
    if not entry:
        send(chat, "تحریم فعال پیدا نشد.")
        return
    left = max(0, int(entry["expires"]) - int(_san_time.time()))
    rows = [
        [b("🔄 تمدید ۱۰ روزه", "san_renew:" + str(target_uid))],
        [b("🕊️ لغو تحریم", "san_lift:" + str(target_uid))],
        [b("⬅️ بازگشت", "san_open")]
    ]
    send(chat,
         f"مدیریت تحریم {entry.get('target_name','کشور')}\n"
         f"زمان باقی‌مانده: {left // 86400} روز و {(left % 86400) // 3600} ساعت",
         rows)

def san_tick():
    db = san_db()
    now = int(_san_time.time())
    changed = False
    for issuer, entries in list(db.get("active", {}).items()):
        keep = []
        for entry in entries:
            expires = int(entry.get("expires", 0))
            target_name = entry.get("target_name", "کشور")
            if expires <= now:
                san_news(
                    f"🕊️ پایان تحریم\n\nتحریم کشور «{target_name}» "
                    "به دلیل تمدید نشدن پس از ۱۰ روز پایان یافت."
                )
                db["history"].append({
                    "action": "expired", "by": issuer,
                    "target": entry.get("target_uid"), "time": now
                })
                changed = True
                continue
            if expires - now <= 86400 and not entry.get("reminded"):
                try:
                    send(issuer,
                         f"⏰ یادآوری تمدید تحریم\n\n"
                         f"کمتر از ۲۴ ساعت تا پایان تحریم «{target_name}» باقی مانده است.\n"
                         "برای تمدید، وارد ریاست جمهوری و بخش تحریم شو.")
                except Exception as e:
                    print("Sanctions reminder error:", repr(e))
                entry["reminded"] = True
                changed = True
            keep.append(entry)
        db["active"][issuer] = keep
    if changed:
        save()

def san_is_target(uid):
    uid = str(uid)
    return any(
        str(x.get("target_uid")) == uid
        for entries in san_db().get("active", {}).values()
        for x in entries
    )

_san_old_income = daily_income
def daily_income(p):
    value = _san_old_income(p)
    uid = next((str(k) for k, v in DB.get("players", {}).items() if v is p), None)
    if uid and san_is_target(uid):
        return int(value * 0.5)
    return value

_san_old_panel = presidency_panel
_san_real_send = send

def _san_send_with_button(chat, text, kb=None):
    if kb is not None:
        has_button = any(
            getattr(btn, "callback_data", None) == "san_open"
            for row in kb for btn in row
        )
        if not has_button:
            kb.insert(max(0, len(kb) - 1), [b("🚫 تحریم", "san_open")])
    return _san_real_send(chat, text, kb)

def presidency_panel(chat, p):
    global send
    original_send = send
    send = _san_send_with_button
    try:
        return _san_old_panel(chat, p)
    finally:
        send = original_send

_san_old_admin_panel = send_admin_panel
def send_admin_panel(chat):
    _san_old_admin_panel(chat)
    send(chat, "🌐 مدیریت تحریم‌ها", [
        [b("🧾 درخواست‌های خرید تحریم", "san_admin_requests")],
        [b("⬅️ بازگشت", "home")]
    ])

_san_old_callback = process_callback
def process_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = query.get("data", "")
    chat = query.get("message", {}).get("chat", {}).get("id")
    if not chat:
        return _san_old_callback(query)

    if data == "san_open":
        answer(cbid)
        p = player(uid)
        if p:
            san_panel(chat, p)
        return

    if data == "san_buy":
        db = san_db()
        if db["unlocked"].get(uid):
            answer(cbid, "قابلیت قبلاً فعال شده است.")
            return
        if db["requests"].get(uid, {}).get("status") == "pending":
            answer(cbid, "درخواست قبلی هنوز بررسی نشده است.")
            return
        db["requests"][uid] = {
            "status": "pending", "created": int(_san_time.time()),
            "price": SANCTION_PRICE_TOMAN
        }
        save()
        answer(cbid, "درخواست خرید ثبت شد.")
        send(chat,
             "🧾 درخواست خرید قابلیت تحریم ثبت شد.\n"
             "مبلغ: ۴۵٬۰۰۰ تومان\n"
             "پس از پرداخت و بررسی مدیر، قابلیت فعال می‌شود.\n"
             "برای هماهنگی پرداخت به مدیر پیام بده: @amir_eaea")
        try:
            send(ADMIN_ID,
                 f"🧾 درخواست خرید قابلیت تحریم\nکشور: {san_country(uid)}\n"
                 f"شناسه: {uid}\nمبلغ: ۴۵٬۰۰۰ تومان",
                 [[b("✅ تأیید", "san_approve:" + uid)],
                  [b("❌ رد", "san_reject:" + uid)]])
        except Exception as e:
            print("Sanctions admin notification error:", repr(e))
        return

    if data == "san_admin_requests":
        if not admin(uid) or uid not in ADMIN_SESSIONS:
            answer(cbid, "دسترسی مدیر لازم است.")
            return
        answer(cbid)
        san_admin_requests(chat)
        return

    if data.startswith("san_approve:") or data.startswith("san_reject:"):
        if not admin(uid) or uid not in ADMIN_SESSIONS:
            answer(cbid, "دسترسی مدیر لازم است.")
            return
        target_uid = data.split(":", 1)[1]
        req = san_db()["requests"].get(target_uid)
        if not req or req.get("status") != "pending":
            answer(cbid, "درخواست معتبر یا در انتظار بررسی نیست.")
            return
        if data.startswith("san_approve:"):
            san_db()["unlocked"][target_uid] = True
            req["status"] = "approved"
            send(target_uid, "✅ قابلیت تحریم برای کشور شما فعال شد.")
            answer(cbid, "قابلیت فعال شد.")
        else:
            req["status"] = "rejected"
            send(target_uid, "❌ درخواست خرید قابلیت تحریم رد شد. برای پیگیری با مدیر تماس بگیر.")
            answer(cbid, "درخواست رد شد.")
        save()
        return

    if data == "san_choose_target":
        answer(cbid)
        san_start_target(chat, uid)
        return

    if data.startswith("san_apply:"):
        answer(cbid)
        san_apply(uid, data.split(":", 1)[1], chat)
        return

    if data.startswith("san_manage:"):
        answer(cbid)
        san_manage(chat, uid, data.split(":", 1)[1])
        return

    if data.startswith("san_renew:"):
        target_uid = data.split(":", 1)[1]
        entry = next((x for x in san_db()["active"].get(uid, [])
                      if str(x.get("target_uid")) == target_uid), None)
        if not entry:
            answer(cbid, "تحریم فعال پیدا نشد.")
            return
        entry["expires"] = int(_san_time.time()) + SANCTION_DAYS * 86400
        entry["reminded"] = False
        san_db()["history"].append({
            "action": "renewed", "by": uid, "target": target_uid,
            "time": int(_san_time.time())
        })
        save()
        answer(cbid, "تحریم برای ۱۰ روز دیگر تمدید شد.")
        san_news(f"🔄 کشور «{san_country(uid)}» تحریم کشور «{entry['target_name']}» را برای ۱۰ روز دیگر تمدید کرد.")
        san_manage(chat, uid, target_uid)
        return

    if data.startswith("san_lift:"):
        target_uid = data.split(":", 1)[1]
        entries = san_db()["active"].get(uid, [])
        entry = next((x for x in entries if str(x.get("target_uid")) == target_uid), None)
        if not entry:
            answer(cbid, "تحریم فعال پیدا نشد.")
            return
        entries.remove(entry)
        san_db()["history"].append({
            "action": "lifted", "by": uid, "target": target_uid,
            "time": int(_san_time.time())
        })
        save()
        answer(cbid, "تحریم لغو شد.")
        san_news(f"🕊️ کشور «{san_country(uid)}» تحریم کشور «{entry['target_name']}» را لغو کرد.")
        san_panel(chat, player(uid))
        return

    # جلوگیری از معامله در بازار/سیستم تجارت برای کشور تحریم‌شده
    if san_is_target(uid) and (
        data == "market" or data == "trade" or
        data.startswith(("market_", "trade_", "tr_market", "deal_"))
    ):
        answer(cbid, "🚫 تجارت کشور شما به دلیل تحریم مختل شده است.")
        return

    return _san_old_callback(query)

_san_old_message = process_message
def process_message(msg):
    return _san_old_message(msg)

_san_old_tick = st_daily_tick
def st_daily_tick():
    san_tick()
    return _san_old_tick()

# ===== END FATEHAN SANCTIONS SYSTEM V1 =====





# ===== FATEHAN WORLD SYSTEMS V1 =====
import re as _world_re
import time as _world_time

WORLD_CHANNEL = "@akhbar_world_war_fatehan"
WORLD_VOTE_SECONDS = 86400
WORLD_MARKET = DB.setdefault("black_market", {
    "next_id": 1, "listings": {}, "history": []
})
WORLD_UN = DB.setdefault("united_nations", {
    "next_id": 1, "proposals": {}, "relations": {},
    "sanctions": {}, "history": []
})

def world_save():
    save()

def world_is_sanctioned(uid):
    now = int(_world_time.time())
    entry = WORLD_UN["sanctions"].get(str(uid))
    if not entry:
        return False
    if int(entry.get("expires", 0)) <= now:
        WORLD_UN["sanctions"].pop(str(uid), None)
        world_save()
        return False
    return True

def world_relation_blocked(a, b_uid):
    a, b_uid = str(a), str(b_uid)
    key = "|".join(sorted((a, b_uid)))
    return bool(WORLD_UN["relations"].get(key, {}).get("broken"))

def world_equipment_count(p, kind, name):
    if kind == "vip":
        return vip_count(p, name)
    try:
        return max(0, int(p.get("equipment", {}).get(name, 0)))
    except Exception:
        return 0

def world_equipment_change(p, kind, name, amount):
    amount = int(amount)
    if kind == "vip":
        set_vip_count(p, name, vip_count(p, name) + amount)
    else:
        p.setdefault("equipment", {})
        p["equipment"][name] = max(
            0, int(p["equipment"].get(name, 0)) + amount
        )

def world_market_menu(chat):
    rows = [
        [b("🛒 مشاهده آگهی‌های بازار", "wm_list")],
        [b("➕ ثبت آگهی فروش", "wm_create")],
        [b("📜 آگهی‌های من", "wm_mine")],
        [b("⬅️ بازگشت", "home")]
    ]
    send(chat, "🏴 بازار سیاه تجهیزات\n\nخریدوفروش تجهیزات عادی و VIP با قیمت‌گذاری آزاد کشورها.", rows)

def world_market_items(chat, uid):
    p = player(uid)
    if not p:
        send(chat, "ابتدا کشور بساز.")
        return
    rows = []
    for name, count in p.get("equipment", {}).items():
        try:
            count = int(count)
        except Exception:
            count = 0
        if count > 0 and name in EQUIPMENT:
            rows.append([b("⚙️ " + name + " | عادی", "wm_item:normal:" + name)])
    for name in VIP_STORE:
        if vip_count(p, name) > 0:
            rows.append([b("⭐ " + name + " | VIP", "wm_item:vip:" + name)])
    rows.append([b("⬅️ بازگشت", "black_market")])
    send(chat, "کالایی را که می‌خواهی بفروشی انتخاب کن:", rows)

def world_market_list(chat, uid, mine=False):
    rows = []
    listings = WORLD_MARKET["listings"]
    for lid, item in list(listings.items()):
        if item.get("status") != "active":
            continue
        if mine and str(item.get("seller")) != str(uid):
            continue
        if not mine and str(item.get("seller")) == str(uid):
            pass
        label = (
            str(item.get("name")) + " | " +
            ("VIP" if item.get("kind") == "vip" else "عادی") +
            " | تعداد: " + str(item.get("quantity")) +
            " | هر عدد: " + format(int(item.get("price", 0)), ",") + " سکه"
        )
        rows.append([b(label[:60], "wm_view:" + str(lid))])
    rows.append([b("⬅️ بازگشت", "black_market")])
    send(chat, "📦 فهرست آگهی‌های بازار:", rows)

def world_market_view(chat, uid, lid):
    item = WORLD_MARKET["listings"].get(str(lid))
    if not item or item.get("status") != "active":
        send(chat, "این آگهی دیگر فعال نیست.")
        return
    seller = str(item["seller"])
    rows = []
    if seller == str(uid):
        rows.append([b("❌ لغو آگهی و بازگشت کالا", "wm_cancel:" + str(lid))])
    else:
        rows.append([b("🛒 خرید یک واحد", "wm_buy:" + str(lid) + ":1")])
        rows.append([b("🛒 خرید همه موجودی", "wm_buy:" + str(lid) + ":all")])
    rows.append([b("⬅️ بازگشت", "wm_list")])
    send(
        chat,
        "🏷️ آگهی بازار سیاه\n\n"
        "کالا: " + str(item["name"]) + "\n"
        "نوع: " + ("VIP" if item["kind"] == "vip" else "عادی") + "\n"
        "فروشنده: " + str(item["seller_country"]) + "\n"
        "موجودی آگهی: " + str(item["quantity"]) + "\n"
        "قیمت هر واحد: " + format(int(item["price"]), ",") + " سکه\n"
        "ارزش کل موجودی: " + format(int(item["price"]) * int(item["quantity"]), ",") + " سکه",
        rows
    )

def world_market_begin(chat, uid, kind, name):
    p = player(uid)
    if not p:
        return
    available = world_equipment_count(p, kind, name)
    if available < 1:
        send(chat, "موجودی این کالا کافی نیست.")
        return
    p["world_market_pending"] = {
        "step": "quantity", "kind": kind, "name": name
    }
    save()
    send(chat, "چند عدد از «" + name + "» را برای فروش می‌گذاری؟ موجودی: " + str(available))

def world_market_text(msg, p, uid, chat, text):
    pending = p.get("world_market_pending")
    if not pending:
        return False
    if not text.isdigit() or int(text) < 1:
        send(chat, "لطفاً یک عدد صحیح و مثبت وارد کن.")
        return True
    value = int(text)
    if pending["step"] == "quantity":
        available = world_equipment_count(p, pending["kind"], pending["name"])
        if value > available:
            send(chat, "موجودی کافی نیست. موجودی فعلی: " + str(available))
            return True
        pending["quantity"] = value
        pending["step"] = "price"
        save()
        send(chat, "قیمت فروش هر واحد را به سکه وارد کن:")
        return True
    if pending["step"] == "price":
        if value > 10**12:
            send(chat, "قیمت بیش از حد مجاز است.")
            return True
        kind, name = pending["kind"], pending["name"]
        quantity = int(pending["quantity"])
        if world_equipment_count(p, kind, name) < quantity:
            p.pop("world_market_pending", None)
            save()
            send(chat, "موجودی تغییر کرده است؛ آگهی ثبت نشد.")
            return True
        world_equipment_change(p, kind, name, -quantity)
        lid = str(WORLD_MARKET["next_id"])
        WORLD_MARKET["next_id"] += 1
        WORLD_MARKET["listings"][lid] = {
            "seller": str(uid),
            "seller_country": p.get("country", "کشور"),
            "kind": kind, "name": name,
            "quantity": quantity, "price": value,
            "status": "active", "created": int(_world_time.time())
        }
        p.pop("world_market_pending", None)
        WORLD_MARKET["history"].append({
            "action": "listed", "listing": lid, "seller": str(uid),
            "time": int(_world_time.time())
        })
        save()
        send(chat, "✅ آگهی ثبت شد.\nشناسه آگهی: " + lid +
             "\nتعداد: " + str(quantity) +
             "\nقیمت هر واحد: " + format(value, ",") + " سکه")
        return True
    return False

def world_market_buy(chat, buyer_uid, lid, amount):
    item = WORLD_MARKET["listings"].get(str(lid))
    buyer = player(buyer_uid)
    if not item or item.get("status") != "active" or not buyer:
        send(chat, "آگهی یا کشور خریدار معتبر نیست.")
        return
    seller_uid = str(item["seller"])
    if seller_uid == str(buyer_uid):
        send(chat, "نمی‌توانی آگهی خودت را بخری.")
        return
    if world_is_sanctioned(buyer_uid) or world_is_sanctioned(seller_uid):
        send(chat, "🚫 معامله به دلیل تحریم بین‌المللی امکان‌پذیر نیست.")
        return
    if world_relation_blocked(buyer_uid, seller_uid):
        send(chat, "🚫 روابط دیپلماتیک دو کشور قطع است؛ معامله امکان‌پذیر نیست.")
        return
    seller = player(seller_uid)
    if not seller:
        send(chat, "کشور فروشنده پیدا نشد.")
        return
    available = int(item.get("quantity", 0))
    amount = available if amount == "all" else int(amount)
    if amount < 1 or amount > available:
        send(chat, "تعداد درخواستی معتبر نیست.")
        return
    total = int(item["price"]) * amount
    if int(buyer.get("coins", 0)) < total:
        send(chat, "سکه کافی نداری. مبلغ موردنیاز: " + format(total, ","))
        return
    # تغییرات موجودی و پول در یک عملیات ذخیره می‌شوند.
    buyer["coins"] = int(buyer.get("coins", 0)) - total
    seller["coins"] = int(seller.get("coins", 0)) + total
    world_equipment_change(buyer, item["kind"], item["name"], amount)
    item["quantity"] = available - amount
    if item["quantity"] <= 0:
        item["status"] = "sold"
    WORLD_MARKET["history"].append({
        "action": "sold", "listing": str(lid), "buyer": str(buyer_uid),
        "seller": seller_uid, "quantity": amount, "total": total,
        "time": int(_world_time.time())
    })
    save()
    send(chat, "✅ خرید انجام شد.\nکالا: " + item["name"] +
         "\nتعداد: " + str(amount) +
         "\nمبلغ پرداختی: " + format(total, ",") + " سکه")
    send(seller_uid, "💰 فروش موفق در بازار سیاه\n" +
         item["name"] + "\nتعداد فروخته‌شده: " + str(amount) +
         "\nدریافتی: " + format(total, ",") + " سکه")

def world_market_cancel(chat, uid, lid):
    item = WORLD_MARKET["listings"].get(str(lid))
    if not item or item.get("status") != "active" or str(item.get("seller")) != str(uid):
        send(chat, "این آگهی فعال یا متعلق به تو نیست.")
        return
    p = player(uid)
    if not p:
        return
    world_equipment_change(p, item["kind"], item["name"], int(item["quantity"]))
    item["status"] = "cancelled"
    WORLD_MARKET["history"].append({
        "action": "cancelled", "listing": str(lid),
        "seller": str(uid), "time": int(_world_time.time())
    })
    save()
    send(chat, "✅ آگهی لغو شد و موجودی به انبارت برگشت.")

def world_un_menu(chat):
    rows = [
        [b("📜 مشاهده قطعنامه‌ها و رأی‌گیری‌ها", "un_list")],
        [b("➕ پیشنهاد تحریم بین‌المللی", "un_propose:sanction")],
        [b("🤝 پیشنهاد قطع روابط دیپلماتیک", "un_propose:relations")],
        [b("🌐 وضعیت روابط و تحریم‌ها", "un_status")],
        [b("⬅️ بازگشت", "home")]
    ]
    send(chat, "🏛️ سازمان ملل متحد\n\nمرکز دیپلماسی، قطعنامه‌ها و رأی‌گیری کشورهای بازی.", rows)

def world_un_targets(chat, uid, kind):
    rows = []
    for target_uid, target in DB.get("players", {}).items():
        if str(target_uid) != str(uid) and target.get("country"):
            rows.append([b(str(target["country"]), "un_target:" + kind + ":" + str(target_uid))])
    rows.append([b("⬅️ بازگشت", "un_menu")])
    send(chat, "کشور موردنظر برای طرح قطعنامه را انتخاب کن:", rows)

def world_un_propose(chat, uid, kind, target_uid):
    target_uid = str(target_uid)
    if target_uid not in DB.get("players", {}) or target_uid == str(uid):
        send(chat, "کشور مقصد معتبر نیست.")
        return
    if kind not in ("sanction", "relations"):
        return
    pid = str(WORLD_UN["next_id"])
    WORLD_UN["next_id"] += 1
    proposer = player(uid)
    target = player(target_uid)
    proposal = {
        "id": pid, "kind": kind, "target": target_uid,
        "target_country": target.get("country", "کشور"),
        "proposer": str(uid),
        "proposer_country": proposer.get("country", "کشور"),
        "created": int(_world_time.time()),
        "expires": int(_world_time.time()) + WORLD_VOTE_SECONDS,
        "votes": {}, "status": "voting"
    }
    WORLD_UN["proposals"][pid] = proposal
    save()
    title = "تحریم بین‌المللی" if kind == "sanction" else "قطع روابط دیپلماتیک"
    body = (
        "🏛️ رأی‌گیری رسمی سازمان ملل متحد\n\n"
        "📌 موضوع: " + title + "\n"
        "🌍 کشور پیشنهاددهنده: " + proposal["proposer_country"] + "\n"
        "🎯 کشور هدف: " + proposal["target_country"] + "\n\n"
        "کشورهای عضو می‌توانند رأی موافق، مخالف یا ممتنع بدهند.\n"
        "⏳ پایان رأی‌گیری: ۲۴ ساعت پس از انتشار\n"
        "🗳️ هر کشور فقط یک رأی دارد."
    )
    try:
        send(WORLD_CHANNEL, body, [
            [b("✅ موافق", "un_vote:" + pid + ":yes"),
             b("❌ مخالف", "un_vote:" + pid + ":no")],
            [b("⚪ ممتنع", "un_vote:" + pid + ":abstain")]
        ])
        send(chat, "✅ پیشنهاد در کانال بازی منتشر شد و رأی‌گیری آغاز شد.")
    except Exception as e:
        WORLD_UN["proposals"].pop(pid, None)
        save()
        send(chat, "❌ انتشار رأی‌گیری در کانال ناموفق بود. دسترسی ارسال ربات را بررسی کن.")
        print("UN channel error:", repr(e))

def world_un_vote(uid, pid, vote):
    proposal = WORLD_UN["proposals"].get(str(pid))
    if not proposal or proposal.get("status") != "voting":
        return "این رأی‌گیری فعال نیست."
    if int(proposal["expires"]) <= int(_world_time.time()):
        return "مهلت رأی‌گیری پایان یافته است."
    p = player(uid)
    if not p or not p.get("country"):
        return "برای رأی دادن باید کشور ثبت‌شده داشته باشی."
    if str(uid) in proposal["votes"]:
        return "کشورت قبلاً در این رأی‌گیری شرکت کرده است."
    if vote not in ("yes", "no", "abstain"):
        return "رأی نامعتبر است."
    proposal["votes"][str(uid)] = vote
    save()

    # FATEHAN DIPLOMACY VOTE NEWS V2
    try:
        if proposal.get("kind") in ("sanction", "relations"):
            news_state = DB.setdefault("diplomacy_vote_news", {})
            sent = news_state.setdefault("sent", [])
            event_key = str(pid) + ":" + str(uid)

            if event_key not in sent:
                vote_names = {
                    "yes": "موافق",
                    "no": "مخالف",
                    "abstain": "ممتنع"
                }
                country_name = str(p.get("country", "کشور"))
                target_name = str(proposal.get("target_country", "نامشخص"))

                news = (
                    "🆕️ خبر دیپلماسی\n\n"
                    "🌍 کشور: " + country_name + "\n"
                    "🏛️ موضوع: " + ("تحریم " if proposal.get("kind") == "sanction" else "قطع روابط دیپلماتیک با ") + target_name + "\n"
                    "🗳️ رأی ثبت‌شده: " + vote_names[vote] + "\n\n"
                    "━━━━━━━━━━━━━━━━━━"
                )

                fatehan_publish_news("diplomasi", news)
                sent.append(event_key)
                if len(sent) > 5000:
                    del sent[:-5000]
                save()
    except Exception as error:
        print("DIPLOMACY VOTE NEWS ERROR:", repr(error))

    return "رأی کشور «" + str(p["country"]) + "» ثبت شد."

def world_un_resolve():
    now = int(_world_time.time())
    for pid, proposal in list(WORLD_UN["proposals"].items()):
        if proposal.get("status") != "voting" or int(proposal["expires"]) > now:
            continue
        votes = list(proposal.get("votes", {}).values())
        yes = votes.count("yes")
        no = votes.count("no")
        abstain = votes.count("abstain")
        # اکثریت آرای موافق نسبت به مخالف؛ ممتنع در محاسبه اکثریت وارد نمی‌شود.
        approved = yes > no and yes > 0
        proposal["status"] = "approved" if approved else "rejected"
        proposal["result"] = {"yes": yes, "no": no, "abstain": abstain}
        target_uid = str(proposal["target"])
        target_name = proposal.get("target_country", "کشور")
        if approved and proposal["kind"] == "sanction":
            WORLD_UN["sanctions"][target_uid] = {
                "country": target_name,
                "expires": now + 10 * 86400,
                "proposal": pid
            }
        elif approved and proposal["kind"] == "relations":
            key = "|".join(sorted((str(proposal["proposer"]), target_uid)))
            WORLD_UN["relations"][key] = {
                "broken": True, "proposal": pid, "since": now
            }
        WORLD_UN["history"].append({
            "id": pid, "result": proposal["status"],
            "time": now, "votes": dict(proposal["result"])
        })
        save()
        result_text = (
            "🏛️ نتیجه رأی‌گیری سازمان ملل\n\n"
            "موضوع: " + ("تحریم بین‌المللی" if proposal["kind"] == "sanction" else "قطع روابط دیپلماتیک") + "\n"
            "کشور هدف: " + target_name + "\n\n"
            "✅ موافق: " + str(yes) + "\n"
            "❌ مخالف: " + str(no) + "\n"
            "⚪ ممتنع: " + str(abstain) + "\n\n"
            + ("🟢 قطعنامه تصویب شد." if approved else "🔴 قطعنامه تصویب نشد.")
        )
        try:
            send(WORLD_CHANNEL, result_text)
        except Exception as e:
            print("UN result announcement error:", repr(e))

def world_un_status(chat):
    lines = ["🌐 وضعیت سازمان ملل", ""]
    sanctions = WORLD_UN.get("sanctions", {})
    active = []
    now = int(_world_time.time())
    for uid, item in list(sanctions.items()):
        if int(item.get("expires", 0)) > now:
            active.append(item.get("country", "کشور"))
    lines.append("🚫 تحریم‌های فعال: " + ("، ".join(active) if active else "ندارد"))
    broken = sum(1 for x in WORLD_UN.get("relations", {}).values() if x.get("broken"))
    lines.append("🤝 روابط دیپلماتیک قطع‌شده: " + str(broken))
    voting = sum(1 for x in WORLD_UN.get("proposals", {}).values() if x.get("status") == "voting")
    lines.append("🗳️ رأی‌گیری‌های در جریان: " + str(voting))
    send(chat, "\n".join(lines), [[b("⬅️ بازگشت", "un_menu")]])

# افزودن دکمه‌های بازار و سازمان ملل به منوی اصلی
_world_old_menu = main_menu
def main_menu(uid=None):
    rows = _world_old_menu(uid)
    rows.insert(0, [b("🏴 بازار سیاه", "black_market"),
                    b("🏛️ سازمان ملل", "un_menu")])
    return rows

# اعمال تحریم سازمان ملل روی درآمد روزانه
_world_old_income = daily_income
def daily_income(p):
    value = _world_old_income(p)
    uid = next((str(k) for k, v in DB.get("players", {}).items() if v is p), None)
    if uid and world_is_sanctioned(uid):
        value = int(value * 0.5)
    return value

# جلوگیری از انتشار لینک در بیانیه
_world_old_message = process_message
def process_message(msg):
    chat = msg.get("chat", {}).get("id")
    uid = str(msg.get("from", {}).get("id", ""))
    text = (msg.get("text") or "").strip()
    p = player(uid)
    if p and p.get("statement_pending"):
        patterns = (
            r"https?://", r"www\.", r"\b[a-z0-9.-]+\.(?:com|net|org|ir|io|app|me|co|info)\b",
            r"t\.me/", r"bale\.ai/", r"telegram\.me/"
        )
        if any(_world_re.search(pattern, text, _world_re.I) for pattern in patterns):
            send(chat, "🚫 انتشار لینک در بیانیه ممنوع است.\nلطفاً لینک را حذف کن و متن بیانیه را دوباره بفرست.")
            return
    if p and p.get("world_market_pending"):
        if world_market_text(msg, p, uid, chat, text):
            return
    return _world_old_message(msg)

# پردازش دکمه‌های بازار و سازمان ملل
_world_old_callback = process_callback
def process_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = query.get("data", "")
    message = query.get("message", {})
    chat = message.get("chat", {}).get("id")
    if not chat:
        return _world_old_callback(query)

    p = player(uid)

    if data == "black_market":
        answer(cbid)
        world_market_menu(chat)
        return
    if data == "wm_create":
        answer(cbid)
        world_market_items(chat, uid)
        return
    if data == "wm_list":
        answer(cbid)
        world_market_list(chat, uid)
        return
    if data == "wm_mine":
        answer(cbid)
        world_market_list(chat, uid, True)
        return
    if data.startswith("wm_item:"):
        if not p:
            answer(cbid, "ابتدا کشور بساز.")
            return
        parts = data.split(":", 2)
        if len(parts) != 3 or parts[1] not in ("vip", "normal"):
            answer(cbid, "کالای نامعتبر.")
            return
        answer(cbid)
        world_market_begin(chat, uid, "vip" if parts[1] == "vip" else "normal", parts[2])
        return
    if data.startswith("wm_view:"):
        answer(cbid)
        world_market_view(chat, uid, data.split(":", 1)[1])
        return
    if data.startswith("wm_buy:"):
        parts = data.split(":")
        if len(parts) != 3:
            answer(cbid, "درخواست نامعتبر.")
            return
        answer(cbid)
        world_market_buy(chat, uid, parts[1], parts[2])
        return
    if data.startswith("wm_cancel:"):
        answer(cbid)
        world_market_cancel(chat, uid, data.split(":", 1)[1])
        return

    if data == "un_menu":
        answer(cbid)
        world_un_menu(chat)
        return
    if data.startswith("un_propose:"):
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return
        kind = data.split(":", 1)[1]
        if kind not in ("sanction", "relations"):
            answer(cbid, "موضوع نامعتبر.")
            return
        answer(cbid)
        world_un_targets(chat, uid, kind)
        return
    if data.startswith("un_target:"):
        parts = data.split(":")
        if len(parts) != 3:
            answer(cbid, "درخواست نامعتبر.")
            return
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return
        answer(cbid)
        world_un_propose(chat, uid, parts[1], parts[2])
        return
    if data.startswith("un_vote:"):
        parts = data.split(":")
        if len(parts) != 3:
            answer(cbid, "درخواست نامعتبر.")
            return
        result = world_un_vote(uid, parts[1], parts[2])
        answer(cbid, result)
        return
    if data == "un_status":
        answer(cbid)
        world_un_status(chat)
        return
    if data == "un_list":
        answer(cbid)
        lines = ["📜 قطعنامه‌های سازمان ملل", ""]
        for pid, item in list(WORLD_UN["proposals"].items())[-15:]:
            status = item.get("status")
            label = {"voting": "در حال رأی‌گیری", "approved": "تصویب‌شده", "rejected": "ردشده"}.get(status, status)
            lines.append(
                "#" + str(pid) + " | " + str(item.get("target_country")) +
                " | " + label
            )
        send(chat, "\n".join(lines), [[b("⬅️ بازگشت", "un_menu")]])
        return

    # قطع روابط و تحریم سازمان ملل، انتقال دارایی را در هر دو جهت متوقف می‌کند.
    if data.startswith(("tr_to:", "tr_kind:", "tr_item:")):
        target_uid = None
        if data.startswith("tr_to:"):
            target_uid = data.split(":", 1)[1]
        elif p:
            target_uid = str(p.get("transfer_state", {}).get("target", ""))
        if target_uid and (
            world_is_sanctioned(uid) or world_is_sanctioned(target_uid)
            or world_relation_blocked(uid, target_uid)
        ):
            answer(cbid, "🚫 انتقال به دلیل تحریم یا قطع روابط دیپلماتیک امکان‌پذیر نیست.")
            return

    return _world_old_callback(query)

# کنترل پایان رأی‌گیری و انقضای تحریم‌ها
_world_old_tick = st_daily_tick
def st_daily_tick():
    world_un_resolve()
    now = int(_world_time.time())
    changed = False
    for uid, item in list(WORLD_UN.get("sanctions", {}).items()):
        if int(item.get("expires", 0)) <= now:
            WORLD_UN["sanctions"].pop(uid, None)
            changed = True
            try:
                send(WORLD_CHANNEL, "🕊️ پایان تحریم سازمان ملل\nتحریم کشور «" + str(item.get("country", "کشور")) + "» به پایان رسید.")
            except Exception as e:
                print("UN sanction expiry announcement error:", repr(e))
    if changed:
        save()
    return _world_old_tick()

# ===== END FATEHAN WORLD SYSTEMS V1 =====





# ===== FATEHAN REFERRAL SYSTEM V1 =====

REFERRAL_INVITER_REWARD = 4000000
REFERRAL_NEW_USER_REWARD = 4000

DB.setdefault("referral_pending", {})
DB.setdefault("referral_claimed", {})
DB.setdefault("referral_stats", {})
DB.setdefault("referral_bot_username", "")

def referral_get_username():
    cached = str(DB.get("referral_bot_username", "")).strip()
    if cached:
        return cached.lstrip("@")

    try:
        info = api("getMe")
        username = str(info.get("username", "")).strip().lstrip("@")
        if username:
            DB["referral_bot_username"] = username
            save()
            return username
    except Exception as e:
        print("Referral getMe error:", repr(e))

    return ""

def referral_link(uid):
    username = referral_get_username()
    if not username:
        return None
    return "https://ble.ir/" + username + "?start=ref_" + str(uid)

def referral_panel(chat, uid):
    uid = str(uid)
    p = player(uid)
    if not p or not p.get("country"):
        send(chat, "ابتدا کشور خودت را ثبت کن.")
        return

    link = referral_link(uid)
    if not link:
        send(chat, "❌ دریافت لینک اختصاصی ناموفق بود. دوباره تلاش کن.")
        return

    stats = DB.setdefault("referral_stats", {})
    count = int(stats.get(uid, 0))

    send(
        chat,
        "👥 دعوت دوستان به جنگ جهانی فاتحان\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🔗 لینک اختصاصی دعوت تو:\n"
        + link + "\n\n"
        "🎁 پاداش هر دعوت موفق:\n"
        "👑 معرف: ۴٬۰۰۰٬۰۰۰ سکه\n"
        "🌍 کاربر جدید: ۴٬۰۰۰ سکه\n\n"
        "🏆 تعداد دعوت‌های موفق تو: " + str(count) + "\n"
        "💰 مجموع پاداش دریافتی: "
        + format(count * REFERRAL_INVITER_REWARD, ",") + " سکه\n\n"
        "📌 پاداش فقط پس از ثبت موفق کشور کاربر جدید پرداخت می‌شود.\n"
        "هر حساب فقط یک‌بار می‌تواند از این طرح استفاده کند.",
        [[b("🔄 به‌روزرسانی آمار", "referral")],
         [b("⬅️ بازگشت", "home")]]
    )

def referral_process_start(msg):
    uid = str(msg.get("from", {}).get("id", ""))
    text = (msg.get("text") or "").strip()

    if not uid or not text.startswith("/start"):
        return msg

    parts = text.split()
    if len(parts) < 2 or not parts[1].startswith("ref_"):
        return msg

    inviter = parts[1][4:]
    if not inviter.isdigit() or inviter == uid:
        msg["text"] = "/start"
        return msg

    # فقط کاربر کاملاً جدید می‌تواند معرف دریافت کند.
    existing = player(uid)
    inviter_player = player(inviter)

    if (
        (not existing or not existing.get("country"))
        and inviter_player
        and inviter_player.get("country")
        and uid not in DB["referral_claimed"]
        and uid not in DB["referral_pending"]
    ):
        DB["referral_pending"][uid] = inviter
        save()

    # پارامتر لینک را از دستور شروع حذف می‌کنیم تا ثبت‌نام اصلی اجرا شود.
    msg["text"] = "/start"
    return msg

def referral_reward(uid, inviter):
    uid, inviter = str(uid), str(inviter)

    if uid == inviter:
        return False

    if uid in DB.setdefault("referral_claimed", {}):
        return False

    new_country = player(uid)
    inviter_country = player(inviter)

    if not new_country or not new_country.get("country"):
        return False

    if not inviter_country or not inviter_country.get("country"):
        return False

    # ثبت دریافت قبل از پرداخت برای جلوگیری از پاداش تکراری
    DB["referral_claimed"][uid] = {
        "inviter": inviter,
        "time": int(time.time()),
        "country": new_country.get("country")
    }

    new_country["coins"] = (
        int(new_country.get("coins", 0))
        + REFERRAL_NEW_USER_REWARD
    )

    inviter_country["coins"] = (
        int(inviter_country.get("coins", 0))
        + REFERRAL_INVITER_REWARD
    )

    stats = DB.setdefault("referral_stats", {})
    stats[inviter] = int(stats.get(inviter, 0)) + 1

    DB["referral_pending"].pop(uid, None)
    save()

    try:
        send(
            uid,
            "🎉 کشور تو با لینک دعوت ثبت شد!\n\n"
            "🎁 پاداش ثبت‌نام: ۴٬۰۰۰ سکه\n"
            "💰 موجودی فعلی: "
            + format(int(new_country["coins"]), ",") + " سکه"
        )
    except Exception as e:
        print("Referral new user notification error:", repr(e))

    try:
        send(
            inviter,
            "🎊 دعوت موفق!\n\n"
            "کشور «" + str(new_country.get("country", "کشور جدید"))
            + "» با لینک اختصاصی تو ثبت شد.\n"
            "👑 پاداش تو: ۴٬۰۰۰٬۰۰۰ سکه\n"
            "🏆 تعداد دعوت موفق: " + str(stats[inviter])
            + "\n💰 موجودی فعلی: "
            + format(int(inviter_country["coins"]), ",") + " سکه"
        )
    except Exception as e:
        print("Referral inviter notification error:", repr(e))

    return True

# اتصال به ثبت کشور؛ فقط بعد از ثبت موفق پاداش می‌دهد.
_ref_old_new_player = new_player

def new_player(uid, country):
    result = _ref_old_new_player(uid, country)
    if result:
        uid = str(uid)
        inviter = DB.get("referral_pending", {}).get(uid)
        if inviter:
            referral_reward(uid, inviter)
    return result

# دریافت لینک اختصاصی از دستور /start
_ref_old_process_message = process_message

def process_message(msg):
    msg = dict(msg)
    msg = referral_process_start(msg)
    return _ref_old_process_message(msg)

# نمایش دکمه معرفی دوستان در منوی اصلی
_ref_old_main_menu = main_menu

def main_menu(uid=None):
    rows = _ref_old_main_menu(uid)
    exists = any(
        button.get("callback_data") == "referral"
        for row in rows for button in row
    )
    if not exists:
        row = [b("👥 دعوت دوستان", "referral")]
        if uid is not None and admin(uid) and rows:
            rows.insert(len(rows) - 1, row)
        else:
            rows.append(row)
    return rows

# پردازش دکمه دعوت دوستان
_ref_old_process_callback = process_callback

def process_callback(query):
    data = query.get("data", "")
    uid = str(query.get("from", {}).get("id", ""))
    chat = query.get("message", {}).get("chat", {}).get("id")
    cbid = query.get("id")

    if data == "referral":
        answer(cbid)
        if chat:
            referral_panel(chat, uid)
        return

    return _ref_old_process_callback(query)

# ===== END FATEHAN REFERRAL SYSTEM V1 =====



# ===== FATEHAN COMMERCE SYSTEM V1 =====
# این بخش را قبل از خط if __name__ == "__main__": در فایل اصلی قرار بده.

import time as _cm_time

COMMERCE_RESOURCES = {
    "نفت": {"price": 120, "stock": 50000, "unit": "بشکه"},
    "گاز": {"price": 90, "stock": 50000, "unit": "واحد"},
    "فولاد": {"price": 75, "stock": 50000, "unit": "تن"},
    "غذا": {"price": 35, "stock": 80000, "unit": "بسته"},
    "طلا": {"price": 450, "stock": 10000, "unit": "واحد"},
    "پوشاک": {"price": 55, "stock": 50000, "unit": "بسته"},
}

COMMERCE_TRANSPORTS = {
    "کشتی تجاری": {
        "price": 15000, "capacity": 500, "mode": "sea",
        "building": "مرکز دریایی", "eta": 1800,
        "description": "برای حمل کالاهای عمومی از مسیر دریایی"
    },
    "نفتکش": {
        "price": 25000, "capacity": 1200, "mode": "tanker",
        "building": "مرکز دریایی", "eta": 2700,
        "description": "ویژه حمل نفت"
    },
    "هواپیمای تجاری": {
        "price": 20000, "capacity": 150, "mode": "air",
        "building": "فرودگاه غیرنظامی", "eta": 900,
        "description": "برای حمل سریع کالاهای سبک"
    },
}

COMMERCE_PRODUCTION = {
    "نفت": {"buildings": {"پالایشگاه نفت": 100}, "infra": {"انبار نفت": 20}},
    "گاز": {"buildings": {"پتروشیمی": 70}, "infra": {}},
    "فولاد": {"buildings": {"کارخانه فولاد": 60}, "infra": {}},
    "غذا": {"buildings": {"کارخانه رب‌سازی": 80}, "infra": {}},
    "طلا": {"buildings": {}, "infra": {"معدن طلا": 8}},
    "پوشاک": {"buildings": {"تولیدی لباس": 45}, "infra": {}},
}

def commerce_db():
    state = DB.setdefault("commerce_system", {})
    state.setdefault("market", {
        "prices": {name: int(info["price"]) for name, info in COMMERCE_RESOURCES.items()},
        "stock": {name: int(info["stock"]) for name, info in COMMERCE_RESOURCES.items()},
        "history": []
    })
    state.setdefault("contracts", {})
    state.setdefault("next_contract_id", 1)
    state.setdefault("history", [])
    for uid, p in DB.get("players", {}).items():
        p.setdefault("trade_resources", {})
        p.setdefault("trade_fleet", {})
        p.setdefault("trade_fleet_busy", {})
        p.setdefault("trade_last_production", int(_cm_time.time()))
    return state

def commerce_number(value):
    try:
        return max(0, int(value or 0))
    except (TypeError, ValueError):
        return 0

def commerce_fmt(value):
    return format(commerce_number(value), ",")

def commerce_is_blocked(uid_a, uid_b):
    uid_a, uid_b = str(uid_a), str(uid_b)
    try:
        return (
            world_is_sanctioned(uid_a)
            or world_is_sanctioned(uid_b)
            or world_relation_blocked(uid_a, uid_b)
        )
    except Exception:
        return False

def commerce_accrue(uid, p):
    """تولید منابع بر اساس ساختمان‌ها؛ حداکثر هفت روز در هر نوبت."""
    now = int(_cm_time.time())
    last = commerce_number(p.get("trade_last_production", now))
    elapsed = max(0, min(now - last, 7 * 86400))
    if elapsed < 60:
        return
    days = elapsed / 86400.0
    stock = p.setdefault("trade_resources", {})
    buildings = p.get("buildings", {}) or {}
    infra = p.get("infra", {}) or {}
    for resource, rules in COMMERCE_PRODUCTION.items():
        daily = 0
        for name, rate in rules["buildings"].items():
            daily += commerce_number(buildings.get(name, 0)) * rate
        for name, rate in rules["infra"].items():
            daily += commerce_number(infra.get(name, 0)) * rate
        if daily:
            stock[resource] = commerce_number(stock.get(resource, 0)) + int(daily * days)
    p["trade_last_production"] = now
    save()

def commerce_price(resource):
    market = commerce_db()["market"]
    return commerce_number(market["prices"].get(
        resource, COMMERCE_RESOURCES[resource]["price"]
    ))

def commerce_price_shift(resource, direction, quantity):
    """تقاضا قیمت را بالا و عرضه قیمت را پایین می‌آورد؛ تغییر محدود و تدریجی است."""
    market = commerce_db()["market"]
    old = commerce_price(resource)
    steps = max(1, min(8, commerce_number(quantity) // 250 + 1))
    if direction == "up":
        new = min(1000000, old + max(1, old * steps // 100))
    else:
        new = max(1, old - max(1, old * steps // 100))
    market["prices"][resource] = int(new)
    return old, int(new)

def commerce_record(event):
    state = commerce_db()
    event["time"] = int(_cm_time.time())
    state["history"].append(event)
    state["history"] = state["history"][-500:]
    state["market"]["history"].append(dict(event))
    state["market"]["history"] = state["market"]["history"][-500:]

def commerce_resources_text(uid):
    p = player(uid)
    if not p:
        return "کشور پیدا نشد."
    commerce_accrue(uid, p)
    lines = [
        "📦 انبار منابع کشور",
        "━━━━━━━━━━━━━━",
        "منابع با ساختمان‌های تولیدی به‌مرور افزایش پیدا می‌کنند.",
        ""
    ]
    for name, info in COMMERCE_RESOURCES.items():
        amount = commerce_number(p.get("trade_resources", {}).get(name, 0))
        lines.append(
            f"• {name}: {commerce_fmt(amount)} {info['unit']}"
        )
    return "\n".join(lines)

def commerce_market_text():
    market = commerce_db()["market"]
    lines = ["🌐 بازار جهانی منابع", "━━━━━━━━━━━━━━"]
    for name, info in COMMERCE_RESOURCES.items():
        price = commerce_price(name)
        stock = commerce_number(market["stock"].get(name, 0))
        lines.append(
            f"• {name}: هر {info['unit']} {commerce_fmt(price)} سکه"
            f" | موجودی بازار: {commerce_fmt(stock)}"
        )
    lines += [
        "",
        "قیمت‌ها با خرید و فروش بازیکنان تغییر می‌کنند."
    ]
    return "\n".join(lines)

def commerce_main(chat, uid):
    p = player(uid)
    if not p:
        send(chat, "ابتدا کشور خودت را ثبت کن.")
        return
    commerce_accrue(uid, p)
    rows = [
        [b("🌐 بازار جهانی منابع", "cm_market")],
        [b("📦 انبار و تولید منابع", "cm_resources")],
        [b("🛒 خرید از بازار جهانی", "cm_buy_menu"),
         b("💰 فروش به بازار جهانی", "cm_sell_menu")],
        [b("🚢 خرید ناوگان تجاری", "cm_fleet")],
        [b("📝 ایجاد قرارداد بین کشورها", "cm_new_contract")],
        [b("📩 قراردادهای دریافتی", "cm_incoming"),
         b("📤 قراردادهای ارسالی", "cm_outgoing")],
        [b("🚚 محموله‌های در مسیر", "cm_shipments")],
        [b("📜 تاریخچه تجارت", "cm_history")],
        [b("🏆 رتبه‌بندی تجارت", "cm_rank")],
        [b("⬅️ بازگشت به منوی اصلی", "home")]
    ]
    send(chat, "🚢✈️ مرکز تجارت جهانی\n\n"
         "تجارت منابع از طریق کشتی، نفتکش و هواپیمای تجاری؛ "
         "همراه با بازار جهانی و قراردادهای دوجانبه.", rows)

def commerce_resource_menu(chat, uid, action):
    rows = []
    for name in COMMERCE_RESOURCES:
        price = commerce_price(name)
        label = name + " | " + commerce_fmt(price) + " سکه برای هر واحد"
        rows.append([b(label[:60], "cm_" + action + ":" + name)])
    rows.append([b("⬅️ بازگشت", "cm_home")])
    send(chat, "کالای موردنظر را انتخاب کن:", rows)

def commerce_begin_market_amount(chat, uid, action, resource):
    if resource not in COMMERCE_RESOURCES:
        send(chat, "منبع انتخاب‌شده معتبر نیست.")
        return
    p = player(uid)
    if not p:
        return
    commerce_accrue(uid, p)
    p["commerce_pending"] = {
        "step": "market_amount", "action": action, "resource": resource
    }
    save()
    if action == "buy":
        send(chat, f"چه تعداد «{resource}» از بازار جهانی می‌خری؟\n"
             f"قیمت فعلی هر واحد: {commerce_fmt(commerce_price(resource))} سکه")
    else:
        available = commerce_number(p.get("trade_resources", {}).get(resource, 0))
        send(chat, f"چه تعداد «{resource}» می‌فروشی؟\nموجودی انبار: {commerce_fmt(available)}")

def commerce_transport_total(p, vehicle):
    total = commerce_number(p.get("trade_fleet", {}).get(vehicle, 0))
    equipment = p.get("equipment", {}) or {}
    if vehicle == "کشتی تجاری":
        total += commerce_number(equipment.get("کشتی تجاری", 0))
    elif vehicle == "نفتکش":
        total += commerce_number(equipment.get("نفتکش با قابلیت حمل 2 میلیون بشکه نفت", 0))
        total += commerce_number(equipment.get("نفتکش با قابلیت حمل 5 میلیون بشکه نفت", 0))
    return total

def commerce_fleet_menu(chat, uid):
    p = player(uid)
    if not p:
        return
    rows = []
    for name, info in COMMERCE_TRANSPORTS.items():
        owned = commerce_transport_total(p, name)
        busy = commerce_number(p.get("trade_fleet_busy", {}).get(name, 0))
        rows.append([b(
            f"{name} | {commerce_fmt(info['price'])} سکه | موجودی: {owned} | فعال: {busy}",
            "cm_fleet_item:" + name
        )])
    rows.append([b("⬅️ بازگشت", "cm_home")])
    send(chat, "🚢✈️ ناوگان تجاری\n\n"
         "برای خرید وسیله حمل‌ونقل، آن را انتخاب کن.\n"
         "کشتی و نفتکش به مرکز دریایی و هواپیمای تجاری به فرودگاه غیرنظامی نیاز دارد.",
         rows)

def commerce_fleet_begin(chat, uid, vehicle):
    if vehicle not in COMMERCE_TRANSPORTS:
        send(chat, "وسیله حمل‌ونقل معتبر نیست.")
        return
    p = player(uid)
    if not p:
        return
    info = COMMERCE_TRANSPORTS[vehicle]
    required = info["building"]
    if required == "مرکز دریایی":
        owned_building = commerce_number(p.get("military_buildings", {}).get(required, 0))
    else:
        owned_building = commerce_number(p.get("infra", {}).get(required, 0))
    if owned_building < 1:
        send(chat, "برای خرید این وسیله ابتدا باید «" + required + "» را بسازی.")
        return
    p["commerce_pending"] = {"step": "fleet_quantity", "vehicle": vehicle}
    save()
    send(chat, f"چند عدد «{vehicle}» می‌خری؟\n"
         f"قیمت هر عدد: {commerce_fmt(info['price'])} سکه\n"
         f"ظرفیت هر سفر: {commerce_fmt(info['capacity'])} واحد")

def commerce_contract_targets(chat, uid):
    rows = []
    for target_uid, target in DB.get("players", {}).items():
        if str(target_uid) == str(uid) or not target.get("country"):
            continue
        rows.append([b(str(target["country"])[:55], "cm_target:" + str(target_uid))])
    rows.append([b("⬅️ بازگشت", "cm_home")])
    send(chat, "کشور مقصد قرارداد را انتخاب کن:", rows)

def commerce_contract_resources(chat):
    rows = [
        [b(name, "cm_contract_resource:" + name)]
        for name in COMMERCE_RESOURCES
    ]
    rows.append([b("⬅️ بازگشت", "cm_new_contract")])
    send(chat, "چه منبعی را می‌خواهی صادر کنی؟", rows)

def commerce_contract_modes(chat, uid, resource):
    rows = []
    for vehicle, info in COMMERCE_TRANSPORTS.items():
        if vehicle == "نفتکش" and resource != "نفت":
            continue
        rows.append([b(
            f"{vehicle} | ظرفیت {commerce_fmt(info['capacity'])}",
            "cm_mode:" + vehicle
        )])
    rows.append([b("⬅️ بازگشت", "cm_contract_resources")])
    send(chat, "روش حمل محموله را انتخاب کن:", rows)

def commerce_transport_available(p, vehicle):
    total = commerce_transport_total(p, vehicle)
    busy = commerce_number(p.get("trade_fleet_busy", {}).get(vehicle, 0))
    return max(0, total - busy)

def commerce_start_contract_text(chat, uid, target_uid, resource, vehicle):
    p = player(uid)
    target = player(target_uid)
    if not p or not target or str(uid) == str(target_uid):
        send(chat, "کشور مقصد معتبر نیست.")
        return
    if commerce_is_blocked(uid, target_uid):
        send(chat, "🚫 به دلیل تحریم یا قطع روابط دیپلماتیک، قرارداد تجاری ممکن نیست.")
        return
    if vehicle not in COMMERCE_TRANSPORTS or resource not in COMMERCE_RESOURCES:
        send(chat, "اطلاعات قرارداد معتبر نیست.")
        return
    if vehicle == "نفتکش" and resource != "نفت":
        send(chat, "نفتکش فقط برای حمل نفت قابل استفاده است.")
        return
    if commerce_transport_available(p, vehicle) < 1:
        send(chat, "وسیله حمل‌ونقل آزاد از این نوع نداری. از بخش ناوگان تجاری خرید کن.")
        return
    p["commerce_pending"] = {
        "step": "contract_quantity",
        "target": str(target_uid),
        "resource": resource,
        "vehicle": vehicle
    }
    save()
    info = COMMERCE_TRANSPORTS[vehicle]
    available = commerce_number(p.get("trade_resources", {}).get(resource, 0))
    send(chat, f"چه تعداد «{resource}» صادر می‌کنی؟\n"
         f"موجودی انبار: {commerce_fmt(available)}\n"
         f"ظرفیت این وسیله در هر سفر: {commerce_fmt(info['capacity'])}")

def commerce_pending_text(msg, p, uid, chat, text):
    pending = p.get("commerce_pending")
    if not pending:
        return False
    if text in ("/cancel", "لغو", "انصراف"):
        p.pop("commerce_pending", None)
        save()
        send(chat, "عملیات تجارت لغو شد.", [[b("🏠 تجارت", "cm_home")]])
        return True
    if not text.isdigit() or int(text) < 1:
        send(chat, "لطفاً فقط یک عدد صحیح و مثبت بفرست. برای لغو /cancel را ارسال کن.")
        return True
    value = int(text)
    if value > 1000000000:
        send(chat, "عدد واردشده بیش از سقف مجاز است.")
        return True
    step = pending.get("step")

    if step == "market_amount":
        resource = pending["resource"]
        action = pending["action"]
        market = commerce_db()["market"]
        p.setdefault("trade_resources", {})
        if action == "buy":
            price = commerce_price(resource)
            total = price * value
            available_stock = commerce_number(market["stock"].get(resource, 0))
            if value > available_stock:
                send(chat, "موجودی بازار کافی نیست. موجودی فعلی: " + commerce_fmt(available_stock))
                return True
            if commerce_number(p.get("coins", 0)) < total:
                send(chat, "سکه کافی نداری. مبلغ لازم: " + commerce_fmt(total))
                return True
            p["coins"] = commerce_number(p.get("coins", 0)) - total
            p["trade_resources"][resource] = commerce_number(p["trade_resources"].get(resource, 0)) + value
            market["stock"][resource] = available_stock - value
            old, new = commerce_price_shift(resource, "up", value)
            commerce_record({"type": "market_buy", "uid": str(uid), "resource": resource,
                             "quantity": value, "total": total, "price_before": old, "price_after": new})
            p.pop("commerce_pending", None)
            save()
            send(chat, "✅ خرید از بازار جهانی انجام شد.\n"
                 f"کالا: {resource}\nتعداد: {commerce_fmt(value)}\n"
                 f"مبلغ: {commerce_fmt(total)} سکه\n"
                 f"قیمت جدید هر واحد: {commerce_fmt(new)} سکه")
            return True
        available = commerce_number(p["trade_resources"].get(resource, 0))
        if value > available:
            send(chat, "موجودی انبار کافی نیست. موجودی: " + commerce_fmt(available))
            return True
        unit_price = commerce_price(resource)
        total = unit_price * value
        p["trade_resources"][resource] = available - value
        market["stock"][resource] = commerce_number(market["stock"].get(resource, 0)) + value
        p["coins"] = commerce_number(p.get("coins", 0)) + total
        old, new = commerce_price_shift(resource, "down", value)
        commerce_record({"type": "market_sell", "uid": str(uid), "resource": resource,
                         "quantity": value, "total": total, "price_before": old, "price_after": new})
        p.pop("commerce_pending", None)
        save()
        send(chat, "✅ فروش به بازار جهانی انجام شد.\n"
             f"کالا: {resource}\nتعداد: {commerce_fmt(value)}\n"
             f"دریافتی: {commerce_fmt(total)} سکه\n"
             f"قیمت جدید هر واحد: {commerce_fmt(new)} سکه")
        return True

    if step == "fleet_quantity":
        vehicle = pending["vehicle"]
        info = COMMERCE_TRANSPORTS[vehicle]
        total = info["price"] * value
        if commerce_number(p.get("coins", 0)) < total:
            send(chat, "سکه کافی نداری. مبلغ لازم: " + commerce_fmt(total))
            return True
        p["coins"] = commerce_number(p.get("coins", 0)) - total
        p.setdefault("trade_fleet", {})
        p["trade_fleet"][vehicle] = commerce_number(p["trade_fleet"].get(vehicle, 0)) + value
        p.pop("commerce_pending", None)
        commerce_record({"type": "fleet_purchase", "uid": str(uid),
                         "vehicle": vehicle, "quantity": value, "total": total})
        save()
        send(chat, "✅ خرید ناوگان انجام شد.\n"
             f"وسیله: {vehicle}\nتعداد: {value}\n"
             f"مبلغ کل: {commerce_fmt(total)} سکه")
        return True

    if step == "contract_quantity":
        resource = pending["resource"]
        vehicle = pending["vehicle"]
        available = commerce_number(p.get("trade_resources", {}).get(resource, 0))
        capacity = COMMERCE_TRANSPORTS[vehicle]["capacity"]
        if value > available:
            send(chat, "موجودی منابع کافی نیست. موجودی: " + commerce_fmt(available))
            return True
        if value > capacity:
            send(chat, "این وسیله در هر سفر حداکثر " + commerce_fmt(capacity) + " واحد حمل می‌کند.")
            return True
        pending["quantity"] = value
        pending["step"] = "contract_price"
        save()
        send(chat, f"قیمت فروش هر واحد «{resource}» را به سکه وارد کن:")
        return True

    if step == "contract_price":
        if value > 1000000000:
            send(chat, "قیمت هر واحد بیش از حد مجاز است.")
            return True
        target_uid = str(pending["target"])
        target = player(target_uid)
        resource = pending["resource"]
        vehicle = pending["vehicle"]
        if not target or commerce_is_blocked(uid, target_uid):
            p.pop("commerce_pending", None)
            save()
            send(chat, "کشور مقصد در دسترس نیست یا تجارت میان دو کشور مسدود شده است.")
            return True
        if commerce_transport_available(p, vehicle) < 1:
            p.pop("commerce_pending", None)
            save()
            send(chat, "وسیله حمل‌ونقل آزاد در دسترس نیست.")
            return True
        if commerce_number(p.get("trade_resources", {}).get(resource, 0)) < int(pending["quantity"]):
            p.pop("commerce_pending", None)
            save()
            send(chat, "موجودی منابع تغییر کرده و قرارداد ثبت نشد.")
            return True
        state = commerce_db()
        cid = str(state["next_contract_id"])
        state["next_contract_id"] = int(state["next_contract_id"]) + 1
        contract = {
            "id": cid, "seller": str(uid), "buyer": target_uid,
            "seller_country": str(p.get("country", "کشور")),
            "buyer_country": str(target.get("country", "کشور")),
            "resource": resource, "quantity": int(pending["quantity"]),
            "unit_price": value, "vehicle": vehicle,
            "status": "offered", "created": int(_cm_time.time()),
            "expires": int(_cm_time.time()) + 48 * 3600
        }
        state["contracts"][cid] = contract
        p.pop("commerce_pending", None)
        commerce_record({"type": "contract_offered", "contract": cid,
                         "seller": str(uid), "buyer": target_uid,
                         "resource": resource, "quantity": contract["quantity"]})
        save()
        send(chat, "✅ پیشنهاد قرارداد ثبت شد.\n"
             f"شناسه: {cid}\nکشور مقصد: {contract['buyer_country']}\n"
             f"کالا: {resource}\nتعداد: {contract['quantity']}\n"
             f"قیمت هر واحد: {commerce_fmt(value)} سکه\n"
             f"ارزش کل: {commerce_fmt(value * contract['quantity'])} سکه\n"
             "تا ۴۸ ساعت برای کشور مقصد قابل قبول است.")
        try:
            send(target_uid, "📩 پیشنهاد قرارداد تجاری جدید\n\n"
                 f"کشور صادرکننده: {contract['seller_country']}\n"
                 f"کالا: {resource}\nتعداد: {contract['quantity']}\n"
                 f"وسیله حمل: {vehicle}\n"
                 f"قیمت هر واحد: {commerce_fmt(value)} سکه\n"
                 f"مبلغ کل: {commerce_fmt(value * contract['quantity'])} سکه\n"
                 f"شناسه قرارداد: {cid}",
                 [[b("✅ پذیرش قرارداد", "cm_accept:" + cid),
                   b("❌ رد قرارداد", "cm_reject:" + cid)]])
        except Exception as e:
            print("Commerce offer notification error:", repr(e))
        return True
    return False

def commerce_contract_view(chat, uid, cid):
    item = commerce_db()["contracts"].get(str(cid))
    if not item:
        send(chat, "قرارداد پیدا نشد.")
        return
    status_names = {
        "offered": "در انتظار پاسخ",
        "in_transit": "در مسیر حمل",
        "delivered": "تحویل‌شده",
        "rejected": "ردشده",
        "cancelled": "لغوشده",
        "expired": "منقضی‌شده",
        "failed": "ناموفق"
    }
    total = commerce_number(item.get("quantity")) * commerce_number(item.get("unit_price"))
    text = (
        "📄 جزئیات قرارداد تجاری\n\n"
        f"شناسه: {item.get('id')}\n"
        f"صادرکننده: {item.get('seller_country')}\n"
        f"واردکننده: {item.get('buyer_country')}\n"
        f"کالا: {item.get('resource')}\n"
        f"تعداد: {commerce_fmt(item.get('quantity'))}\n"
        f"وسیله حمل: {item.get('vehicle')}\n"
        f"قیمت هر واحد: {commerce_fmt(item.get('unit_price'))} سکه\n"
        f"مبلغ کل: {commerce_fmt(total)} سکه\n"
        f"وضعیت: {status_names.get(item.get('status'), item.get('status'))}"
    )
    rows = []
    if item.get("status") == "offered":
        if str(item.get("seller")) == str(uid):
            rows.append([b("❌ لغو پیشنهاد", "cm_cancel:" + str(cid))])
        elif str(item.get("buyer")) == str(uid):
            rows.append([b("✅ پذیرش", "cm_accept:" + str(cid)),
                         b("❌ رد", "cm_reject:" + str(cid))])
    rows.append([b("⬅️ بازگشت", "cm_home")])
    send(chat, text, rows)

def commerce_accept(chat, uid, cid):
    state = commerce_db()
    item = state["contracts"].get(str(cid))
    buyer = player(uid)
    if not item or item.get("status") != "offered":
        send(chat, "این پیشنهاد فعال نیست.")
        return
    if str(item.get("buyer")) != str(uid) or not buyer:
        send(chat, "این قرارداد برای کشور تو ارسال نشده است.")
        return
    seller_uid = str(item["seller"])
    seller = player(seller_uid)
    if not seller or commerce_is_blocked(uid, seller_uid):
        send(chat, "🚫 کشور فروشنده در دسترس نیست یا تجارت میان دو کشور مسدود شده است.")
        return
    if int(item.get("expires", 0)) <= int(_cm_time.time()):
        item["status"] = "expired"
        save()
        send(chat, "مهلت پذیرش این قرارداد تمام شده است.")
        return
    vehicle = item["vehicle"]
    resource = item["resource"]
    quantity = commerce_number(item["quantity"])
    total = quantity * commerce_number(item["unit_price"])
    if commerce_transport_available(seller, vehicle) < 1:
        send(chat, "فروشنده وسیله حمل‌ونقل آزاد ندارد؛ قرارداد قابل اجرا نیست.")
        return
    if commerce_number(seller.get("trade_resources", {}).get(resource, 0)) < quantity:
        send(chat, "موجودی منبع فروشنده دیگر کافی نیست.")
        return
    if commerce_number(buyer.get("coins", 0)) < total:
        send(chat, "سکه کافی برای پذیرش قرارداد نداری. مبلغ لازم: " + commerce_fmt(total))
        return
    # کالا و وجه در زمان پذیرش به امانت سیستم می‌روند تا تحویل کامل شود.
    seller["trade_resources"][resource] = commerce_number(seller["trade_resources"].get(resource, 0)) - quantity
    buyer["coins"] = commerce_number(buyer.get("coins", 0)) - total
    seller.setdefault("trade_fleet_busy", {})
    seller["trade_fleet_busy"][vehicle] = commerce_number(seller["trade_fleet_busy"].get(vehicle, 0)) + 1
    item["status"] = "in_transit"
    item["accepted"] = int(_cm_time.time())
    item["due_at"] = item["accepted"] + int(COMMERCE_TRANSPORTS[vehicle]["eta"])
    item["escrow"] = total
    item["reserved_resource"] = quantity
    commerce_record({"type": "contract_accepted", "contract": str(cid),
                     "seller": seller_uid, "buyer": str(uid), "total": total})
    save()
    eta = int(COMMERCE_TRANSPORTS[vehicle]["eta"])
    send(chat, "✅ قرارداد پذیرفته شد و محموله حرکت کرد.\n"
         f"شناسه: {cid}\nزمان تقریبی رسیدن: {eta // 60} دقیقه")
    send(seller_uid, "🚚 محموله قرارداد تجاری حرکت کرد.\n"
         f"قرارداد: {cid}\nمقصد: {item['buyer_country']}\n"
         f"مبلغ در امانت: {commerce_fmt(total)} سکه")

def commerce_reject(chat, uid, cid):
    item = commerce_db()["contracts"].get(str(cid))
    if not item or item.get("status") != "offered":
        send(chat, "این پیشنهاد دیگر فعال نیست.")
        return
    if str(item.get("buyer")) != str(uid):
        send(chat, "فقط کشور مقصد می‌تواند پیشنهاد را رد کند.")
        return
    item["status"] = "rejected"
    item["resolved"] = int(_cm_time.time())
    commerce_record({"type": "contract_rejected", "contract": str(cid),
                     "buyer": str(uid), "seller": str(item.get("seller"))})
    save()
    send(chat, "پیشنهاد قرارداد رد شد.")
    try:
        send(str(item["seller"]), "❌ پیشنهاد قرارداد شماره " + str(cid) + " توسط کشور مقصد رد شد.")
    except Exception:
        pass

def commerce_cancel(chat, uid, cid):
    item = commerce_db()["contracts"].get(str(cid))
    if not item or item.get("status") != "offered":
        send(chat, "فقط پیشنهادهای در انتظار پاسخ قابل لغو هستند.")
        return
    if str(item.get("seller")) != str(uid):
        send(chat, "فقط صادرکننده می‌تواند پیشنهاد را لغو کند.")
        return
    item["status"] = "cancelled"
    item["resolved"] = int(_cm_time.time())
    commerce_record({"type": "contract_cancelled", "contract": str(cid),
                     "seller": str(uid)})
    save()
    send(chat, "پیشنهاد قرارداد لغو شد.")

def commerce_tick():
    state = commerce_db()
    now = int(_cm_time.time())
    changed = False
    for uid, p in DB.get("players", {}).items():
        old_last = commerce_number(p.get("trade_last_production", now))
        if now - old_last >= 60:
            commerce_accrue(uid, p)
            changed = True
    for cid, item in list(state["contracts"].items()):
        status = item.get("status")
        if status == "offered" and int(item.get("expires", 0)) <= now:
            item["status"] = "expired"
            item["resolved"] = now
            changed = True
            continue
        if status != "in_transit" or int(item.get("due_at", 0)) > now:
            continue
        seller_uid = str(item.get("seller"))
        buyer_uid = str(item.get("buyer"))
        seller = player(seller_uid)
        buyer = player(buyer_uid)
        vehicle = item.get("vehicle")
        resource = item.get("resource")
        quantity = commerce_number(item.get("reserved_resource", item.get("quantity", 0)))
        total = commerce_number(item.get("escrow", 0))
        if seller:
            busy = commerce_number(seller.get("trade_fleet_busy", {}).get(vehicle, 0))
            seller.setdefault("trade_fleet_busy", {})[vehicle] = max(0, busy - 1)
        if buyer and seller:
            buyer.setdefault("trade_resources", {})
            buyer["trade_resources"][resource] = commerce_number(
                buyer["trade_resources"].get(resource, 0)
            ) + quantity
            seller["coins"] = commerce_number(seller.get("coins", 0)) + total
            item["status"] = "delivered"
        elif buyer:
            # اگر کشور فروشنده در طول مسیر حذف شده باشد، وجه امانی خریدار برمی‌گردد.
            buyer["coins"] = commerce_number(buyer.get("coins", 0)) + total
            item["status"] = "failed"
        else:
            item["status"] = "failed"
        item["delivered_at"] = now
        if item["status"] == "delivered":
            commerce_price_shift(resource, "up", quantity)
        commerce_record({"type": "contract_delivered" if item["status"] == "delivered" else "contract_failed",
                         "contract": str(cid), "seller": seller_uid,
                         "buyer": buyer_uid, "resource": resource,
                         "quantity": quantity, "total": total})
        changed = True
        if buyer:
            try:
                send(buyer_uid, "📦 محموله تجاری تحویل شد.\n"
                     f"کشور صادرکننده: {item.get('seller_country')}\n"
                     f"کالا: {resource}\nتعداد: {commerce_fmt(quantity)}\n"
                     f"قرارداد: {cid}")
            except Exception as e:
                print("Commerce buyer delivery notification error:", repr(e))
        if seller:
            try:
                send(seller_uid, "💰 محموله با موفقیت تحویل شد.\n"
                     f"قرارداد: {cid}\nدریافتی: {commerce_fmt(total)} سکه")
            except Exception as e:
                print("Commerce seller delivery notification error:", repr(e))
    if changed:
        save()

def commerce_contract_list(chat, uid, direction):
    rows = []
    for cid, item in commerce_db()["contracts"].items():
        match = (
            str(item.get("buyer")) == str(uid) if direction == "incoming"
            else str(item.get("seller")) == str(uid)
        )
        if not match:
            continue
        status = {
            "offered": "در انتظار", "in_transit": "در مسیر",
            "delivered": "تحویل", "rejected": "ردشده",
            "cancelled": "لغو", "expired": "منقضی", "failed": "ناموفق"
        }.get(item.get("status"), item.get("status"))
        rows.append([b(f"#{cid} | {item.get('resource')} | {status}", "cm_view:" + str(cid))])
    rows.append([b("⬅️ بازگشت", "cm_home")])
    send(chat, "📄 فهرست قراردادها:", rows)

def commerce_shipments(chat, uid):
    rows = []
    for cid, item in commerce_db()["contracts"].items():
        if item.get("status") == "in_transit" and str(uid) in (
            str(item.get("seller")), str(item.get("buyer"))
        ):
            left = max(0, int(item.get("due_at", 0)) - int(_cm_time.time()))
            rows.append([b(
                f"#{cid} | {item.get('resource')} | {left // 60} دقیقه",
                "cm_view:" + str(cid)
            )])
    rows.append([b("⬅️ بازگشت", "cm_home")])
    send(chat, "🚚 محموله‌های در مسیر:", rows)

def commerce_history(chat, uid):
    lines = ["📜 تاریخچه تجارت کشور", "━━━━━━━━━━━━━━"]
    entries = [
        x for x in commerce_db().get("history", [])
        if str(uid) in (str(x.get("uid")), str(x.get("seller")),
                        str(x.get("buyer")), str(x.get("seller_uid")))
    ][-15:]
    if not entries:
        lines.append("هنوز معامله‌ای ثبت نشده است.")
    for item in reversed(entries):
        kind = item.get("type", "معامله")
        lines.append(
            f"• {kind} | {item.get('resource', item.get('vehicle', ''))}"
            f" | تعداد: {item.get('quantity', '-')}"
        )
    send(chat, "\n".join(lines), [[b("⬅️ بازگشت", "cm_home")]])

def commerce_ranking(chat):
    totals = {}
    for item in commerce_db().get("history", []):
        if item.get("type") not in ("market_sell", "contract_delivered"):
            continue
        uid = str(item.get("uid") or item.get("seller") or "")
        if not uid:
            continue
        totals[uid] = totals.get(uid, 0) + commerce_number(item.get("quantity"))
    ranked = sorted(totals.items(), key=lambda x: x[1], reverse=True)[:10]
    lines = ["🏆 رتبه‌بندی تجارت", "━━━━━━━━━━━━━━"]
    if not ranked:
        lines.append("هنوز آمار تجاری ثبت نشده است.")
    for index, (uid, amount) in enumerate(ranked, 1):
        p = player(uid)
        country = p.get("country", "کشور حذف‌شده") if p else "کشور حذف‌شده"
        lines.append(f"{index}. {country}: {commerce_fmt(amount)} واحد")
    send(chat, "\n".join(lines), [[b("⬅️ بازگشت", "cm_home")]])

def commerce_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = query.get("data", "")
    chat = query.get("message", {}).get("chat", {}).get("id")
    if not chat:
        return False
    p = player(uid)

    # تحریم بین‌المللی، دسترسی به همه بخش‌های تجارت را متوقف می‌کند.
    if data == "commerce" or data.startswith("cm_"):
        try:
            if world_is_sanctioned(uid):
                answer(cbid, "🚫 تجارت کشور شما به دلیل تحریم بین‌المللی مسدود است.")
                return True
        except Exception:
            pass

    if data == "commerce":
        answer(cbid)
        commerce_main(chat, uid)
        return True
    if data == "cm_home":
        answer(cbid)
        commerce_main(chat, uid)
        return True
    if data == "cm_market":
        answer(cbid)
        send(chat, commerce_market_text(), [[b("⬅️ بازگشت", "cm_home")]])
        return True
    if data == "cm_resources":
        answer(cbid)
        send(chat, commerce_resources_text(uid), [[b("⬅️ بازگشت", "cm_home")]])
        return True
    if data == "cm_buy_menu":
        answer(cbid)
        commerce_resource_menu(chat, uid, "buy")
        return True
    if data == "cm_sell_menu":
        answer(cbid)
        commerce_resource_menu(chat, uid, "sell")
        return True
    if data.startswith("cm_buy:") or data.startswith("cm_sell:"):
        action, resource = data.split(":", 1)
        answer(cbid)
        commerce_begin_market_amount(chat, uid, action[3:], resource)
        return True
    if data == "cm_fleet":
        answer(cbid)
        commerce_fleet_menu(chat, uid)
        return True
    if data.startswith("cm_fleet_item:"):
        answer(cbid)
        commerce_fleet_begin(chat, uid, data.split(":", 1)[1])
        return True
    if data == "cm_new_contract":
        answer(cbid)
        commerce_contract_targets(chat, uid)
        return True
    if data.startswith("cm_target:"):
        target_uid = data.split(":", 1)[1]
        if not p or not player(target_uid) or target_uid == uid:
            answer(cbid, "کشور مقصد معتبر نیست.")
            return True
        if commerce_is_blocked(uid, target_uid):
            answer(cbid, "تجارت میان این دو کشور مسدود است.")
            return True
        p["commerce_draft"] = {"target": target_uid}
        save()
        answer(cbid)
        commerce_contract_resources(chat)
        return True
    if data == "cm_contract_resources":
        answer(cbid)
        commerce_contract_resources(chat)
        return True
    if data.startswith("cm_contract_resource:"):
        resource = data.split(":", 1)[1]
        if not p or resource not in COMMERCE_RESOURCES:
            answer(cbid, "منبع نامعتبر.")
            return True
        p.setdefault("commerce_draft", {})["resource"] = resource
        save()
        answer(cbid)
        commerce_contract_modes(chat, uid, resource)
        return True
    if data.startswith("cm_mode:"):
        vehicle = data.split(":", 1)[1]
        draft = p.get("commerce_draft", {}) if p else {}
        if not p or vehicle not in COMMERCE_TRANSPORTS or not draft.get("target") or not draft.get("resource"):
            answer(cbid, "اطلاعات قرارداد ناقص است.")
            return True
        answer(cbid)
        commerce_start_contract_text(chat, uid, draft["target"], draft["resource"], vehicle)
        p.pop("commerce_draft", None)
        save()
        return True
    if data == "cm_incoming":
        answer(cbid)
        commerce_contract_list(chat, uid, "incoming")
        return True
    if data == "cm_outgoing":
        answer(cbid)
        commerce_contract_list(chat, uid, "outgoing")
        return True
    if data == "cm_shipments":
        answer(cbid)
        commerce_shipments(chat, uid)
        return True
    if data == "cm_history":
        answer(cbid)
        commerce_history(chat, uid)
        return True
    if data == "cm_rank":
        answer(cbid)
        commerce_ranking(chat)
        return True
    if data.startswith("cm_view:"):
        answer(cbid)
        commerce_contract_view(chat, uid, data.split(":", 1)[1])
        return True
    if data.startswith("cm_accept:"):
        answer(cbid)
        commerce_accept(chat, uid, data.split(":", 1)[1])
        return True
    if data.startswith("cm_reject:"):
        answer(cbid)
        commerce_reject(chat, uid, data.split(":", 1)[1])
        return True
    if data.startswith("cm_cancel:"):
        answer(cbid)
        commerce_cancel(chat, uid, data.split(":", 1)[1])
        return True
    return False

# افزودن تجارت به منوی اصلی بدون حذف دکمه‌های قبلی
_cm_old_main_menu = main_menu
def main_menu(uid=None):
    rows = _cm_old_main_menu(uid)
    if not any(
        button.get("callback_data") == "commerce"
        for row in rows for button in row
    ):
        rows.insert(0, [b("🚢✈️ تجارت جهانی", "commerce")])
    return rows

# اتصال دریافت متن‌های تعداد و قیمت به پردازشگر اصلی پیام
_cm_old_process_message = process_message
def process_message(msg):
    chat = msg.get("chat", {}).get("id")
    uid = str(msg.get("from", {}).get("id", ""))
    text = (msg.get("text") or "").strip()
    p = player(uid)
    if chat and p and p.get("commerce_pending"):
        if commerce_pending_text(msg, p, uid, chat, text):
            return
    return _cm_old_process_message(msg)

# اتصال دکمه‌های تجارت به پردازشگر قبلی
_cm_old_process_callback = process_callback
def process_callback(query):
    if commerce_callback(query):
        return
    return _cm_old_process_callback(query)

# اجرای تحویل محموله‌ها و تولید منابع در حلقه اصلی
_cm_old_daily_tick = st_daily_tick
def st_daily_tick():
    commerce_tick()
    return _cm_old_daily_tick()

# آماده‌سازی داده‌های جدید برای بازیکنان قدیمی
commerce_db()

# ===== END FATEHAN COMMERCE SYSTEM V1 =====


# ================= FATEHAN_REVOLT_SYSTEM_V2 =================
# شورش یک قابلیت داستانی داخل بازی است و مستقل از حمله نظامی اجرا می‌شود.
REVOLT_UNIT_SIZE = 1000
REVOLT_UNIT_PRICE = 5000
REVOLT_RESET_SECONDS = 2 * 60 * 60


def revolt_show_countries(chat, uid):
    rows = []
    for target_uid, target in DB.get("players", {}).items():
        if str(target_uid) == str(uid):
            continue
        if not target.get("country") or target.get("revolt_defeated"):
            continue
        rows.append([b("🌍 " + str(target.get("country")), "revolt_country:" + str(target_uid))])
    rows.append([b("⬅️ بازگشت", "battle")])
    if len(rows) == 1:
        send(chat, "فعلاً کشور دیگری برای شورش وجود ندارد.", rows)
    else:
        send(chat, "✊ کشور هدف شورش را انتخاب کن:", rows)


def revolt_begin_request(chat, uid, target_uid):
    p = player(uid)
    target = DB.get("players", {}).get(str(target_uid))
    if not p or not p.get("country"):
        send(chat, "ابتدا کشور خودت را ثبت کن.")
        return
    if not target or not target.get("country") or str(target_uid) == str(uid):
        send(chat, "کشور مقصد معتبر نیست.")
        return
    if target.get("revolt_defeated"):
        send(chat, "این کشور در حال حاضر نابود شده و امکان هدف‌گیری آن وجود ندارد.")
        return
    p["revolt_pending"] = {"target": str(target_uid)}
    save()
    send(
        chat,
        "✊ تعداد شورشگران را وارد کن.\n\n"
        "💰 هزینه هر ۱۰۰۰ شورشگر: ۵۰۰۰ سکه\n"
        "تعداد باید مضربی از ۱۰۰۰ باشد.\n"
        "کشور هدف: " + str(target.get("country")) + "\n"
        "برای لغو، کلمه «لغو» را بفرست."
    )


def revolt_send_channel_reply(original_message, text):
    message_id = None
    if isinstance(original_message, dict):
        message_id = original_message.get("message_id")
    if not message_id:
        raise RuntimeError("شناسه پیام خبر اولیه دریافت نشد")
    return api("sendMessage", {
        "chat_id": GAME_CHANNEL,
        "text": text,
        "reply_to_message_id": message_id
    })


def revolt_archive(entry):
    history = DB.setdefault("revolt_history", [])
    if not isinstance(history, list):
        history = []
        DB["revolt_history"] = history
    history.append(entry)
    # برای جلوگیری از رشد نامحدود فایل ذخیره، آخرین ۵۰۰ رویداد نگه داشته می‌شود.
    if len(history) > 500:
        del history[:-500]


def revolt_reset_due_players():
    now = int(time.time())
    resets = DB.setdefault("revolt_resets", {})
    changed = False
    for target_uid, item in list(resets.items()):
        try:
            reset_at = int(item.get("reset_at", 0))
        except Exception:
            reset_at = 0
        if reset_at and reset_at <= now:
            DB.get("players", {}).pop(str(target_uid), None)
            resets.pop(target_uid, None)
            changed = True
            try:
                send(str(target_uid), "⏳ دوره دو ساعته پایان یافت. اطلاعات کشور قبلی ریست شد؛ اکنون می‌توانی با /start کشور تازه‌ای بسازی.")
            except Exception as e:
                print("Revolt reset notification error:", repr(e))
    if changed:
        save()


def revolt_execute(chat, uid, amount_text):
    p = player(uid)
    pending = p.get("revolt_pending") if p else None
    if not p or not pending:
        return
    if amount_text.strip() in ("لغو", "انصراف", "/cancel"):
        p.pop("revolt_pending", None)
        save()
        send(chat, "درخواست شورش لغو شد.", [[b("⬅️ منوی اصلی", "home")]])
        return
    normalized = amount_text.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789"))
    if not normalized.isdigit() or int(normalized) < REVOLT_UNIT_SIZE:
        send(chat, "تعداد نامعتبر است. حداقل باید ۱۰۰۰ شورشگر وارد کنی؛ یا «لغو» بفرست.")
        return
    amount = int(normalized)
    if amount % REVOLT_UNIT_SIZE != 0:
        send(chat, "تعداد باید مضربی از ۱۰۰۰ باشد؛ مثلاً ۱۰۰۰، ۲۰۰۰ یا ۵۰۰۰.")
        return
    cost = (amount // REVOLT_UNIT_SIZE) * REVOLT_UNIT_PRICE
    if int(p.get("coins", 0)) < cost:
        send(chat, "سکه کافی نداری.\nتعداد شورشگر: " + format(amount, ",") +
             "\nهزینه لازم: " + format(cost, ",") + " سکه\nموجودی: " +
             format(int(p.get("coins", 0)), ",") + " سکه")
        return

    target_uid = str(pending.get("target", ""))
    target = DB.get("players", {}).get(target_uid)
    if not target or not target.get("country") or target_uid == str(uid):
        p.pop("revolt_pending", None)
        save()
        send(chat, "کشور مقصد دیگر معتبر نیست؛ درخواست شورش لغو شد.")
        return
    if target.get("revolt_defeated"):
        p.pop("revolt_pending", None)
        save()
        send(chat, "کشور مقصد قبلاً نابود شده است.")
        return
    if any(str(x.get("target_uid")) == target_uid for x in DB.setdefault("active_revolts", {}).values()):
        p.pop("revolt_pending", None)
        save()
        send(chat, "در حال حاضر علیه این کشور یک شورش فعال وجود دارد.")
        return

    target_country = str(target.get("country", "نامشخص"))
    attacker_country = str(p.get("country", "نامشخص"))
    start_news = (
        "🔴خبر فوری🔴\n\n"
        "شورش هایی سنگین در نزدیکی مناطق نظامی و محل اقامت مسئولین کشور "
        + target_country + " گزارش شده است.\n"
        "مردم درحال شورش هستند.\n"
        "تنها راه جلوگیری ایجاد حکومت نظامی است.\n"
        "کشور " + attacker_country + " مسئولیت شورش را بر عهده گرفته.\n\n"
        "⏳ کشور هدف ۲ ساعت فرصت دارد حکومت نظامی اعلام کند."
    )
    try:
        original_news = send(GAME_CHANNEL, start_news)
    except Exception as e:
        print("Revolt start news error:", repr(e))
        send(chat, "❌ خبر آغاز شورش در کانال منتشر نشد؛ هزینه‌ای از تو کم نشد. بررسی کن ربات در کانال اخبار دسترسی ارسال پیام داشته باشد.")
        return

    now = int(time.time())
    p["coins"] = int(p.get("coins", 0)) - cost
    p.pop("revolt_pending", None)
    revolt_id = str(now) + "_" + str(uid) + "_" + target_uid
    DB.setdefault("active_revolts", {})[revolt_id] = {
        "started_at": now,
        "resolve_at": now + REVOLT_RESET_SECONDS,
        "target_uid": target_uid,
        "target_country": target_country,
        "attacker_uid": str(uid),
        "attacker_country": attacker_country,
        "revolutionaries": amount,
        "cost": cost,
        "channel_message_id": original_news.get("message_id") if isinstance(original_news, dict) else None
    }
    revolt_archive({
        "time": now, "target_uid": target_uid, "target_country": target_country,
        "attacker_uid": str(uid), "attacker_country": attacker_country,
        "revolutionaries": amount, "cost": cost, "result": "pending",
        "resolve_at": now + REVOLT_RESET_SECONDS
    })
    save()
    send(chat, "🚨 شورش آغاز شد و خبر آن در کانال منتشر شد.\n"
         "🌍 کشور هدف: " + target_country +
         "\n⏳ کشور هدف دقیقاً ۲ ساعت فرصت دارد حکومت نظامی اعلام کند."
         "\n💸 هزینه پرداخت‌شده: " + format(cost, ",") + " سکه")
    send(target_uid, "🔴 علیه کشور تو شورش آغاز شده است!\n"
         "⏳ از زمان انتشار خبر، ۲ ساعت فرصت داری از طریق پنل ریاست‌جمهوری حکومت نظامی اعلام کنی.\n"
         "اگر تا پایان مهلت حکومت نظامی فعال نباشد، شورش موفق می‌شود.")


def revolt_resolve_due():
    """پس از پایان مهلت دوساعته، وضعیت حکومت نظامی کشور هدف بررسی می‌شود."""
    now = int(time.time())
    active = DB.setdefault("active_revolts", {})
    changed = False
    for revolt_id, item in list(active.items()):
        try:
            resolve_at = int(item.get("resolve_at", 0))
        except Exception:
            resolve_at = 0
        if not resolve_at or resolve_at > now:
            continue

        target_uid = str(item.get("target_uid", ""))
        attacker_uid = str(item.get("attacker_uid", ""))
        target = DB.get("players", {}).get(target_uid)
        target_country = str(item.get("target_country", "کشور"))
        attacker_country = str(item.get("attacker_country", "کشور"))
        amount = int(item.get("revolutionaries", 0))
        cost = int(item.get("cost", 0))
        started_at = int(item.get("started_at", now))
        original_news = {"message_id": item.get("channel_message_id")}

        # حکومت نظامی باید در زمان بررسی نهایی روی خود کشور هدف فعال باشد.
        protected = bool(target and target.get("country") and target.get("martial_law", False))
        if protected:
            casualties = min(amount, max(REVOLT_UNIT_SIZE, amount // 2))
            result_news = (
                "🔴خبرفوری🔴\n\n"
                "کشور " + target_country + " موفق به جلوگیری از بیشتر شدن شورش ها شد و شورش ها تا حد قابل توجهی آرام شد.\n"
                "تلفات در این سرکوب: " + format(casualties, ",") + " شورشگر"
            )
            result = "prevented"
            if target:
                try:
                    send(target_uid, "🛡️ حکومت نظامی کشور تو در مهلت دو ساعته مانع موفقیت شورش کشور " + attacker_country + " شد.")
                except Exception as e:
                    print("Revolt target notice error:", repr(e))
        else:
            if target:
                target["happiness"] = 0
                target["revolt_defeated"] = True
                DB.setdefault("revolt_resets", {})[target_uid] = {
                    "reset_at": now + REVOLT_RESET_SECONDS,
                    "country": target_country,
                    "attacker_uid": attacker_uid,
                    "attacker_country": attacker_country
                }
            result_news = (
                "🔴 خبرفوری🔴\n\n"
                "شورش ها در " + target_country + " باعث رسیدن رضایت به ۰ شد و کشور "
                + target_country + " نابود شد.\n"
                "این کشور پس از دو ساعت مجددا ریست شده و می‌تواند کشور بسازد."
            )
            result = "successful"
            try:
                send(target_uid, "🔴 مهلت دو ساعته تمام شد و حکومت نظامی اعلام نشد. کشور تو در بازی بر اثر شورش نابود شد و رضایت مردمی به صفر رسید. تا پایان دوره دو ساعته امکان فعالیت یا ساخت کشور جدید نداری.")
            except Exception as e:
                print("Revolt defeat notice error:", repr(e))

        try:
            revolt_send_channel_reply(original_news, result_news)
        except Exception as e:
            print("Revolt result reply error:", repr(e))
            try:
                send(GAME_CHANNEL, result_news)
            except Exception as send_error:
                print("Revolt fallback news error:", repr(send_error))

        revolt_archive({
            "time": now, "started_at": started_at,
            "target_uid": target_uid, "target_country": target_country,
            "attacker_uid": attacker_uid, "attacker_country": attacker_country,
            "revolutionaries": amount, "cost": cost, "result": result,
            "casualties": casualties if protected else 0,
            "reset_at": (now + REVOLT_RESET_SECONDS) if not protected else None
        })
        try:
            send(attacker_uid,
                 ("🛡️ شورش ناموفق بود؛ کشور هدف در مهلت دو ساعته حکومت نظامی اعلام کرد."
                  "\n📉 تلفات شورشگران: " + format(casualties, ",") + "\n💸 هزینه: " + format(cost, ",") + " سکه")
                 if protected else
                 ("✅ شورش موفق بود.\n🌍 کشور نابودشده: " + target_country +
                  "\n😊 رضایت مردمی: ۰٪\n⏳ کشور هدف دو ساعت دیگر ریست می‌شود."))
        except Exception as e:
            print("Revolt attacker notice error:", repr(e))

        active.pop(revolt_id, None)
        changed = True

    if changed:
        save()


def revolt_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = query.get("data", "")
    chat = query.get("message", {}).get("chat", {}).get("id")
    if not chat:
        return False

    # کشور نابودشده تا پایان مهلت فقط پیام وضعیت دریافت می‌کند.
    p = player(uid)
    if p and p.get("revolt_defeated") and data not in ("noop",):
        answer(cbid, "کشور تو نابود شده است؛ پس از پایان دو ساعت با /start دوباره ثبت‌نام کن.")
        return True

    if data == "battle":
        answer(cbid)
        send(chat, "⚔️ بخش حمله\n\nنوع عملیات را انتخاب کن:", [
            [b("⚔️ حمله نظامی", "battle_military")],
            [b("✊ شورشگر", "revolt")],
            [b("⬅️ بازگشت به منوی اصلی", "home")]
        ])
        return True
    if data == "battle_military":
        answer(cbid)
        attack_show_countries(chat, uid)
        return True
    if data == "revolt":
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return True
        answer(cbid)
        revolt_show_countries(chat, uid)
        return True
    if data.startswith("revolt_country:"):
        if not p or not p.get("country"):
            answer(cbid, "ابتدا کشور بساز.")
            return True
        target_uid = data.split(":", 1)[1]
        target = DB.get("players", {}).get(target_uid)
        if not target or target_uid == uid or not target.get("country"):
            answer(cbid, "کشور مقصد معتبر نیست.")
            return True
        answer(cbid)
        revolt_begin_request(chat, uid, target_uid)
        return True
    return False


# اتصال ورودی تعداد شورشگران به پردازش پیام موجود، بدون دست‌کاری مسیرهای قبلی
_revolt_old_process_message = process_message
def process_message(msg):
    chat = msg.get("chat", {}).get("id")
    uid = str(msg.get("from", {}).get("id", ""))
    text_value = (msg.get("text") or "").strip()
    p = player(uid)
    if p and p.get("revolt_defeated"):
        if text_value == "/start":
            reset = DB.get("revolt_resets", {}).get(uid, {})
            left = int(reset.get("reset_at", 0)) - int(time.time())
            if left > 0:
                send(chat, "⏳ کشور تو هنوز در دوره ریست است. زمان باقی‌مانده: " +
                     str(left // 3600) + " ساعت و " + str((left % 3600) // 60) + " دقیقه.")
                return
            DB.get("players", {}).pop(uid, None)
            DB.get("revolt_resets", {}).pop(uid, None)
            save()
            p = None
        else:
            reset = DB.get("revolt_resets", {}).get(uid, {})
            left = max(0, int(reset.get("reset_at", 0)) - int(time.time()))
            send(chat, "🔴 کشور تو نابود شده است. پس از پایان مهلت دو ساعته با /start کشور تازه بساز.\nزمان باقی‌مانده: " +
                 str(left // 3600) + " ساعت و " + str((left % 3600) // 60) + " دقیقه.")
            return
    if p and p.get("revolt_pending"):
        revolt_execute(chat, uid, text_value)
        return
    return _revolt_old_process_message(msg)


# اتصال دکمه‌های شورش به زنجیره callbackهای قبلی
_revolt_old_process_callback = process_callback
def process_callback(query):
    if revolt_callback(query):
        return
    return _revolt_old_process_callback(query)


# بررسی پایان مهلت ریست کشورها در هر چرخه اصلی ربات
_revolt_old_daily_tick = st_daily_tick
def st_daily_tick():
    revolt_resolve_due()
    revolt_reset_due_players()
    return _revolt_old_daily_tick()

# آماده‌سازی ساختارهای ذخیره‌سازی، بدون تغییر داده‌های موجود
DB.setdefault("revolt_history", [])
DB.setdefault("revolt_resets", {})
DB.setdefault("active_revolts", {})
save()

# ================= END FATEHAN_REVOLT_SYSTEM_V2 =================



# ================= FATEHAN STRAITS CAPTURE SYSTEM V2 =================
# همه محاسبات این بخش امتیازهای انتزاعی داخل بازی هستند.
import random as _st2_random

STRAIT_INITIAL_POWER = 10000
STRAIT_MINE_COST = 5000


def st2_db():
    db = st_db()
    for name, item in db.items():
        item.setdefault("owner", None)
        item.setdefault("closed", False)
        item.setdefault("power", STRAIT_INITIAL_POWER)
        item.setdefault("garrison", {})
        item.setdefault("toll", 0)
        item.setdefault("allowed_countries", [])
        item.setdefault("mined", False)
    return db


def st2_equipment():
    return EQUIPMENT_CATEGORIES.get("کشتیرانی", {})


def st2_count(p, name):
    try:
        return max(0, int(p.get("equipment", {}).get(name, 0)))
    except Exception:
        return 0


def st2_points(name):
    try:
        return max(1, int(attack_item_points(name)))
    except Exception:
        return 1


def st2_garrison_power(item):
    total = 0
    for name, count in (item.get("garrison") or {}).items():
        try:
            total += st2_points(name) * max(0, int(count))
        except Exception:
            pass
    return total


def st2_country_name(uid):
    p = player(str(uid))
    return str(p.get("country", "کشور ناشناس")) if p else "کشور ناشناس"


def st2_news(message):
    try:
        send(GAME_CHANNEL, message)
    except Exception as e:
        print("Strait news error:", repr(e))


def st2_menu(chat, uid):
    st2_db()
    owned = st_owned(uid)
    rows = [
        [b("🌍 فهرست همه تنگه‌ها", "st2_list")],
        [b("⚓ تنگه‌های تحت مالکیت من", "strait_mine")],
        [b("🛢 وضعیت بازار نفت", "strait_oil")],
        [b("⬅️ بازگشت", "home")]
    ]
    send(chat, "⚓ سامانه تنگه‌ها\n\n"
         "تنگه‌های آزاد را می‌توان با نبرد امتیازی تصرف کرد.\n"
         "تعداد تنگه‌های تحت مالکیت تو: " + str(len(owned)), rows)


def st2_list(chat, uid):
    rows = []
    for name, item in st2_db().items():
        owner = item.get("owner")
        status = "🟢 آزاد" if not owner else "🏳️ " + st2_country_name(owner)
        power = max(0, int(item.get("power", STRAIT_INITIAL_POWER)))
        rows.append([b(f"{name} | {status} | قدرت {power:,}", "strait_item:" + name)])
    rows.append([b("⬅️ بازگشت", "straits")])
    send(chat, "🌍 فهرست تنگه‌ها\n\nبرای دیدن وضعیت و گزینه‌های هر تنگه انتخاب کن:", rows)


def st2_item(chat, uid, name):
    item = st2_db().get(name)
    if not item:
        send(chat, "تنگه پیدا نشد.")
        return
    owner = item.get("owner")
    owner_text = "آزاد" if not owner else st2_country_name(owner)
    garrison = st2_garrison_power(item)
    access = item.get("allowed_countries") or []
    access_text = "همه کشورها" if not access else "، ".join(st2_country_name(x) for x in access)
    status = "بسته" if item.get("closed") else "باز"
    text = (
        f"⚓ {name}\n\nمالک: {owner_text}\n"
        f"قدرت باقی‌مانده: {int(item.get('power', STRAIT_INITIAL_POWER)):,}\n"
        f"امتیاز نیروهای مستقر: {garrison:,}\n"
        f"وضعیت: {status}\n"
        f"عوارض عبور: {int(item.get('toll', 0)):,} سکه\n"
        f"کشورهای مجاز: {access_text}\n"
        f"وضعیت مین‌گذاری: {'انجام شده' if item.get('mined') else 'انجام نشده'}"
    )
    rows = []
    if str(owner or "") == str(uid):
        rows += [
            [b("🛡️ اعزام نیرو", "st2_garrison:" + name), b("↩️ بازگرداندن نیرو", "st2_recall:" + name)],
            [b("💰 تعیین عوارض", "st2_toll:" + name), b("🌐 کشورهای مجاز", "st2_access:" + name)],
            [b("🔒 بستن تنگه" if not item.get("closed") else "🔓 بازکردن تنگه", "st2_toggle:" + name)],
            [b("⚓ مین‌گذاری با زیردریایی", "st2_mine:" + name)]
        ]
    else:
        rows.append([b("⚔️ تلاش برای تصرف", "st2_attack:" + name)])
    rows.append([b("⬅️ بازگشت", "st2_list")])
    send(chat, text, rows)


def st2_choose_equipment(chat, uid, name, action):
    p = player(uid)
    if not p or name not in st2_db():
        send(chat, "کشور یا تنگه معتبر نیست.")
        return
    item = st2_db()[name]
    if action in ("garrison", "recall", "mine") and str(item.get("owner") or "") != str(uid):
        send(chat, "فقط مالک تنگه می‌تواند این کار را انجام دهد.")
        return
    if action == "attack" and str(item.get("owner") or "") == str(uid):
        send(chat, "نمی‌توانی برای تصرف تنگه خودت اقدام کنی.")
        return
    rows = []
    for equipment in st2_equipment():
        available = st2_count(p, equipment)
        if action == "recall":
            available = max(0, int(item.get("garrison", {}).get(equipment, 0)))
        if action == "mine" and "زیردریایی" not in equipment:
            continue
        if available > 0:
            rows.append([b(f"{equipment} | موجودی {available}",
                           f"st2_pick:{action}:{name}:{equipment}")])
    rows.append([b("⬅️ بازگشت", "strait_item:" + name)])
    if not rows[:-1]:
        send(chat, "تجهیزات دریایی مناسب در دسترس نیست.", rows)
    else:
        send(chat, "وسیله موردنظر را انتخاب کن:", rows)


def st2_begin_amount(chat, uid, action, name, equipment):
    p = player(uid)
    item = st2_db().get(name)
    if not p or not item:
        send(chat, "درخواست معتبر نیست.")
        return
    if action in ("garrison", "recall", "mine") and str(item.get("owner") or "") != str(uid):
        send(chat, "مالک تنگه نیستی.")
        return
    if action == "mine" and "زیردریایی" not in equipment:
        send(chat, "برای این قابلیت باید زیردریایی انتخاب شود.")
        return
    available = (int(item.get("garrison", {}).get(equipment, 0))
                 if action == "recall" else st2_count(p, equipment))
    if available < 1:
        send(chat, "موجودی کافی نیست.")
        return
    p["strait_pending"] = {
        "action": action, "name": name, "equipment": equipment,
        "max": available
    }
    save()
    prompt = "چند عدد اعزام شود؟" if action == "garrison" else (
        "چند عدد بازگردانده شود؟" if action == "recall" else (
            "تعداد زیردریایی برای مین‌گذاری را وارد کن (۱ کافی است):" if action == "mine"
            else "چند عدد برای تلاش تصرف استفاده شود؟"
        )
    )
    send(chat, f"{prompt}\nموجودی قابل انتخاب: {available}\nبرای لغو «لغو» را بفرست.")


def st2_finish_amount(chat, uid, p, value):
    pending = p.get("strait_pending") or {}
    action, name, equipment = pending.get("action"), pending.get("name"), pending.get("equipment")
    item = st2_db().get(name)
    if not item or action not in ("attack", "garrison", "recall", "mine"):
        p.pop("strait_pending", None)
        save()
        send(chat, "درخواست منقضی یا نامعتبر شد.")
        return True
    if value < 1 or value > int(pending.get("max", 0)):
        send(chat, "تعداد باید بین ۱ و موجودی قابل انتخاب باشد.")
        return True
    if action == "mine":
        owner_player = player(uid) or {}
        alliance_id = str(owner_player.get("alliance") or "")
        alliance = DB.get("alliances", {}).get(alliance_id)
        if not alliance or uid not in [str(x) for x in alliance.get("members", [])]:
            send(chat, "برای مین‌گذاری تنگه باید عضو یک اتحاد باشی.")
            return True
        if st2_garrison_power(item) <= 0:
            send(chat, "برای مین‌گذاری ابتدا باید نیرو در تنگه مستقر کنی.")
            return True
        if value != 1:
            send(chat, "برای مین‌گذاری فقط یک زیردریایی انتخاب کن.")
            return True
        if item.get("mined"):
            send(chat, "این تنگه قبلاً مین‌گذاری شده است.")
            return True
        if int(p.get("coins", 0)) < STRAIT_MINE_COST:
            send(chat, "برای مین‌گذاری ۵٬۰۰۰ سکه لازم داری.")
            return True
        p["coins"] = int(p.get("coins", 0)) - STRAIT_MINE_COST
        p.setdefault("equipment", {})[equipment] = st2_count(p, equipment) - 1
        item["mined"] = True
        item["closed"] = True
        item["power"] = max(1, int(item.get("power", STRAIT_INITIAL_POWER))) * 2
        p.pop("strait_pending", None)
        save()
        news = (f"⚠️ اطلاعیه تنگه‌ها\n\nکشور «{st2_country_name(uid)}» در بازی، تنگه «{name}» را مین‌گذاری کرد.\n"
                "وضعیت تنگه بسته شد و امتیاز امنیت آن دو برابر شد.")
        st2_news(news)
        send(chat, "✅ مین‌گذاری بازی ثبت شد. یک زیردریایی و ۵٬۰۰۰ سکه مصرف شد؛ قدرت تنگه دو برابر شد.")
        return True
    if action == "garrison":
        if str(item.get("owner") or "") != str(uid):
            send(chat, "مالکیت تنگه تغییر کرده است.")
            return True
        p.setdefault("equipment", {})[equipment] = st2_count(p, equipment) - value
        item.setdefault("garrison", {})[equipment] = int(item.get("garrison", {}).get(equipment, 0)) + value
        msg = f"کشور «{st2_country_name(uid)}» تعداد {value} واحد از تجهیزات دریایی بازی را در «{name}» مستقر کرد."
    elif action == "recall":
        current = int(item.get("garrison", {}).get(equipment, 0))
        if value > current or str(item.get("owner") or "") != str(uid):
            send(chat, "موجودی مستقرشده تغییر کرده است.")
            return True
        item["garrison"][equipment] = current - value
        if item["garrison"][equipment] <= 0:
            item["garrison"].pop(equipment, None)
        p.setdefault("equipment", {})[equipment] = st2_count(p, equipment) + value
        msg = f"کشور «{st2_country_name(uid)}» تعداد {value} واحد از نیروهای مستقر در «{name}» را بازگرداند."
    else:
        if str(item.get("owner") or "") == str(uid):
            send(chat, "نمی‌توانی تنگه خودت را تصرف کنی.")
            return True
        if st2_count(p, equipment) < value:
            send(chat, "موجودی تجهیزات تغییر کرده است.")
            return True
        attack_power = st2_points(equipment) * value
        defense_power = max(0, int(item.get("power", STRAIT_INITIAL_POWER))) + st2_garrison_power(item)
        p.setdefault("equipment", {})[equipment] = st2_count(p, equipment) - value
        item["power"] = max(0, int(item.get("power", STRAIT_INITIAL_POWER)) - attack_power)
        success = attack_power >= defense_power
        if success:
            old_owner = item.get("owner")
            item.update({"owner": str(uid), "power": STRAIT_INITIAL_POWER,
                         "garrison": {}, "closed": False, "toll": 0,
                         "allowed_countries": [], "mined": False})
            result = "🟢 تصرف موفق"
            extra = f"مالکیت تنگه به کشور «{st2_country_name(uid)}» منتقل شد."
            if old_owner:
                try:
                    send(str(old_owner), f"⚠️ تنگه «{name}» در بازی به تصرف کشور دیگری درآمد و مالکیت آن منتقل شد.")
                except Exception:
                    pass
        else:
            result = "🔴 تصرف ناموفق"
            extra = f"قدرت باقی‌مانده تنگه: {int(item['power']):,}"
        p.pop("strait_pending", None)
        save()
        st2_news(f"⚓ گزارش نبرد تنگه در بازی\n\nکشور مهاجم: {st2_country_name(uid)}\nتنگه: {name}\nنتیجه: {result}\nامتیاز حمله: {attack_power:,}\n{extra}")
        send(chat, f"{result}\nامتیاز حمله: {attack_power:,}\nقدرت دفاعی پیش از نبرد: {defense_power:,}\n{extra}")
        return True
    p.pop("strait_pending", None)
    save()
    st2_news("⚓ تغییر وضعیت تنگه در بازی\n\n" + msg)
    send(chat, "✅ عملیات انجام شد.\nامتیاز دفاعی نیروهای مستقر: " + format(st2_garrison_power(item), ","))
    return True


def st2_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = query.get("data", "")
    chat = query.get("message", {}).get("chat", {}).get("id")
    if not chat:
        return False
    if data == "straits":
        answer(cbid); st2_menu(chat, uid); return True
    if data == "st2_list":
        answer(cbid); st2_list(chat, uid); return True
    if data == "strait_mine":
        answer(cbid)
        owned = st_owned(uid)
        if not owned:
            send(chat, "هنوز تنگه‌ای در مالکیت تو نیست.", [[b("🌍 فهرست تنگه‌ها", "st2_list")], [b("⬅️ بازگشت", "straits")]])
        else:
            rows = [[b(name + " | قدرت " + format(int(st2_db()[name].get("power", STRAIT_INITIAL_POWER)), ","), "strait_item:" + name)] for name in owned]
            rows.append([b("⬅️ بازگشت", "straits")])
            send(chat, "⚓ تنگه‌های تحت مالکیت تو:", rows)
        return True
    if data.startswith("strait_control:"):
        answer(cbid)
        name = data.split(":", 1)[1]
        st2_item(chat, uid, name)
        return True
    if data.startswith("strait_item:"):
        answer(cbid); st2_item(chat, uid, data.split(":", 1)[1]); return True
    for prefix, action in (("st2_attack:", "attack"), ("st2_garrison:", "garrison"),
                           ("st2_recall:", "recall"), ("st2_mine:", "mine")):
        if data.startswith(prefix):
            name = data[len(prefix):]
            answer(cbid); st2_choose_equipment(chat, uid, name, action); return True
    if data.startswith("st2_pick:"):
        parts = data.split(":", 3)
        if len(parts) != 4:
            answer(cbid, "درخواست نامعتبر."); return True
        _, action, name, equipment = parts
        answer(cbid); st2_begin_amount(chat, uid, action, name, equipment); return True
    if data.startswith("st2_toggle:"):
        name = data.split(":", 1)[1]
        item = st2_db().get(name)
        if not item or str(item.get("owner") or "") != uid:
            answer(cbid, "مالک تنگه نیستی."); return True
        if not item.get("closed"):
            owner_player = player(uid) or {}
            alliance_id = str(owner_player.get("alliance") or "")
            alliance = DB.get("alliances", {}).get(alliance_id)
            if not alliance or uid not in [str(x) for x in alliance.get("members", [])]:
                answer(cbid, "برای بستن تنگه باید عضو یک اتحاد باشی."); return True
            if st2_garrison_power(item) <= 0:
                answer(cbid, "برای بستن تنگه ابتدا باید نیرو در آن مستقر کنی."); return True
        item["closed"] = not bool(item.get("closed"))
        save(); answer(cbid, "وضعیت تنگه تغییر کرد.")
        st2_news(f"⚓ کشور «{st2_country_name(uid)}» تنگه «{name}» را {'بست' if item['closed'] else 'باز کرد'}.")
        st2_item(chat, uid, name); return True
    if data.startswith("st2_toll:"):
        name = data.split(":", 1)[1]
        item = st2_db().get(name)
        if not item or str(item.get("owner") or "") != uid:
            answer(cbid, "مالک تنگه نیستی."); return True
        p = player(uid); p["strait_pending"] = {"action":"toll", "name":name}
        save(); answer(cbid); send(chat, "مبلغ عوارض عبور را به سکه وارد کن (برای رایگان بودن ۰).")
        return True
    if data.startswith("st2_access:"):
        name = data.split(":", 1)[1]
        item = st2_db().get(name)
        if not item or str(item.get("owner") or "") != uid:
            answer(cbid, "مالک تنگه نیستی."); return True
        rows = []
        allowed = set(str(x) for x in item.get("allowed_countries", []))
        for target_uid, target in DB.get("players", {}).items():
            if str(target_uid) == uid or not target.get("country"):
                continue
            label = ("✅ " if str(target_uid) in allowed else "▫️ ") + str(target.get("country"))
            rows.append([b(label, "st2_access_toggle:" + name + ":" + str(target_uid))])
        rows.append([b("🌐 اجازه عبور برای همه کشورها", "st2_access_all:" + name)])
        rows.append([b("⬅️ بازگشت", "strait_item:" + name)])
        answer(cbid); send(chat, "کشورهای مجاز را انتخاب کن. اگر فهرست خالی باشد، عبور برای همه آزاد است:", rows); return True
    if data.startswith("st2_access_toggle:"):
        parts = data.split(":", 2); name, target = parts[1], parts[2]
        item = st2_db().get(name)
        if not item or str(item.get("owner") or "") != uid:
            answer(cbid, "مالک تنگه نیستی."); return True
        allowed = set(str(x) for x in item.get("allowed_countries", []))
        if target in allowed: allowed.remove(target)
        else: allowed.add(target)
        item["allowed_countries"] = sorted(allowed); save(); answer(cbid, "فهرست مجازها به‌روزرسانی شد.")
        # نمایش دوباره فهرست
        query["data"] = "st2_access:" + name
        return st2_callback(query)
    if data.startswith("st2_access_all:"):
        name = data.split(":", 1)[1]; item = st2_db().get(name)
        if item and str(item.get("owner") or "") == uid:
            item["allowed_countries"] = []; save(); answer(cbid, "عبور برای همه آزاد شد."); st2_item(chat, uid, name)
        else: answer(cbid, "مالک تنگه نیستی.")
        return True
    return False


# منوی قبلی خرید پولی تنگه حذف و با فهرست تصرف جایگزین می‌شود.
_st2_old_st_callback = st_callback
def st_callback(query):
    if st2_callback(query):
        return True
    data = query.get("data", "")
    if data.startswith("strait_buy:") or data.startswith("st_admin_") or data.startswith("admin_straits"):
        answer(query.get("id"), "مدیریت تنگه‌ها از طریق بازی و تصرف انجام می‌شود؛ خرید پولی غیرفعال است.")
        return True
    return _st2_old_st_callback(query)

_st2_old_process_callback = process_callback
def process_callback(query):
    return _st2_old_process_callback(query)

_st2_old_process_message = process_message
def process_message(msg):
    uid = str(msg.get("from", {}).get("id", ""))
    chat = msg.get("chat", {}).get("id")
    text_value = (msg.get("text") or "").strip()
    p = player(uid)
    if p and p.get("strait_pending"):
        pending = p.get("strait_pending") or {}
        if text_value in ("لغو", "/cancel", "انصراف"):
            p.pop("strait_pending", None); save(); send(chat, "عملیات تنگه لغو شد."); return
        if not text_value.isdigit():
            send(chat, "لطفاً فقط عدد صحیح بفرست؛ برای لغو «لغو» را ارسال کن."); return
        value = int(text_value)
        if pending.get("action") == "toll":
            if value < 0 or value > 1000000000:
                send(chat, "مبلغ عوارض معتبر نیست."); return
            item = st2_db().get(pending.get("name"))
            if not item or str(item.get("owner") or "") != uid:
                p.pop("strait_pending", None); save(); send(chat, "مالکیت تنگه تغییر کرده است."); return
            item["toll"] = value; p.pop("strait_pending", None); save()
            st2_news(f"⚓ کشور «{st2_country_name(uid)}» عوارض عبور از «{pending['name']}» را {value:,} سکه تعیین کرد.")
            send(chat, "✅ عوارض عبور ثبت شد: " + format(value, ",") + " سکه"); return
        st2_finish_amount(chat, uid, p, value); return
    return _st2_old_process_message(msg)

# مهاجرت امن: داده‌های قبلی حفظ می‌شوند و فقط فیلدهای جدید افزوده می‌شوند.
st2_db()
save()
# ================= END FATEHAN STRAITS CAPTURE SYSTEM V2 =================


# ================= FATEHAN SANCTIONS FREE ELIGIBILITY V2 =================
def san2_eligible(uid):
    uid = str(uid)
    invites = int(DB.get("referral_stats", {}).get(uid, 0) or 0)
    wins = int((player(uid) or {}).get("successful_attacks", 0) or 0)
    return invites >= 5 and wins >= 50, invites, wins


def san_panel(chat, p):
    uid = str(p.get("uid", ""))
    if not uid:
        uid = next((str(k) for k, v in DB.get("players", {}).items() if v is p), str(chat))
    ok, invites, wins = san2_eligible(uid)
    db = san_db()
    rows = []
    if ok:
        db.setdefault("unlocked", {})[uid] = True
        rows.append([b("🚫 اعمال تحریم علیه کشور", "san_choose_target")])
        for item in db.get("active", {}).get(uid, []):
            rows.append([b("📋 تمدید/لغو تحریم: " + str(item.get("target_name", "کشور")),
                           "san_manage:" + str(item.get("target_uid", "")))])
        text = "🌐 سامانه تحریم\n\nقابلیت برای کشور تو رایگان و فعال است."
    else:
        text = ("🌐 سامانه تحریم\n\nبرای فعال‌سازی رایگان باید هر دو شرط را داشته باشی:\n"
                f"👥 دعوت موفق: {invites}/5\n🏆 پیروزی: {wins}/50\n\n"
                "پس از رسیدن به هر دو حد، امکان اعمال تحریم فعال می‌شود.")
    rows.append([b("⬅️ بازگشت به ریاست جمهوری", "presidency")])
    send(chat, text, rows)


def san_start_target(chat, uid):
    ok, invites, wins = san2_eligible(uid)
    if not ok:
        send(chat, f"شرایط تحریم تکمیل نیست. دعوت موفق: {invites}/5 | پیروزی: {wins}/50")
        return
    db = san_db(); db.setdefault("unlocked", {})[str(uid)] = True
    rows = []
    for target_uid, target in DB.get("players", {}).items():
        if str(target_uid) == str(uid) or not target.get("country"):
            continue
        if not any(str(x.get("target_uid")) == str(target_uid) for x in db.get("active", {}).get(str(uid), [])):
            rows.append([b("🌍 " + str(target.get("country")), "san_apply:" + str(target_uid))])
    rows.append([b("⬅️ بازگشت", "san_open")])
    send(chat, "کشور موردنظر برای تحریم را انتخاب کن:", rows)


_san2_old_apply = san_apply
def san_apply(uid, target_uid, chat):
    ok, invites, wins = san2_eligible(uid)
    if not ok:
        send(chat, f"شرایط تحریم تکمیل نیست. دعوت موفق: {invites}/5 | پیروزی: {wins}/50")
        return
    san_db().setdefault("unlocked", {})[str(uid)] = True
    return _san2_old_apply(uid, target_uid, chat)


_san2_old_callback = process_callback
def process_callback(query):
    data = query.get("data", "")
    if data == "san_buy" or data == "san_admin_requests" or data.startswith(("san_approve:", "san_reject:")):
        answer(query.get("id"), "خرید و مدیریت ادمین این قابلیت حذف شده است؛ تحریم رایگان و مشروط به ۵ دعوت موفق و ۵۰ پیروزی است.")
        return
    return _san2_old_callback(query)


# حذف دکمه‌های خرید/مدیریت تحریم از پنل ادمین؛ پنل اصلی و سایر گزینه‌ها حفظ می‌شوند.
_san2_base_admin_panel = _st_old_admin_panel
def send_admin_panel(chat):
    return _san2_base_admin_panel(chat)

# ================= END FATEHAN SANCTIONS FREE ELIGIBILITY V2 =================

# عبور محموله‌های دریایی از یکی از تنگه‌های باز و مجاز؛ عوارض به مالک می‌رسد.
def st2_trade_route(seller_uid, buyer_uid):
    passages = list(st2_db().items())
    if not passages:
        return None
    # هر محموله دریایی در شبیه‌سازی بازی از یک گذرگاه تصادفی عبور می‌کند.
    name, item = _st2_random.choice(passages)
    if item.get("closed"):
        return None
    allowed = [str(x) for x in (item.get("allowed_countries") or [])]
    if allowed and (str(seller_uid) not in allowed or str(buyer_uid) not in allowed):
        return None
    return name, item


_st2_old_commerce_accept = commerce_accept
def commerce_accept(chat, uid, cid):
    contract = commerce_db().get("contracts", {}).get(str(cid))
    if not contract or contract.get("status") != "offered":
        return _st2_old_commerce_accept(chat, uid, cid)
    vehicle = contract.get("vehicle")
    if vehicle not in COMMERCE_TRANSPORTS or COMMERCE_TRANSPORTS[vehicle].get("mode") not in ("sea", "tanker"):
        return _st2_old_commerce_accept(chat, uid, cid)
    seller_uid = str(contract.get("seller", ""))
    buyer_uid = str(uid)
    route = st2_trade_route(seller_uid, buyer_uid)
    if not route:
        send(chat, "🚫 هیچ تنگه باز و مجازی برای عبور این محموله دریایی در دسترس نیست.")
        return
    route_name, route_item = route
    toll = max(0, int(route_item.get("toll", 0) or 0)) if route_item.get("owner") else 0
    seller = player(seller_uid)
    if toll and (not seller or int(seller.get("coins", 0) or 0) < toll):
        send(chat, "🚫 سکه فروشنده برای پرداخت عوارض عبور تنگه کافی نیست؛ قرارداد حرکت نکرد.")
        return
    before_status = contract.get("status")
    _st2_old_commerce_accept(chat, uid, cid)
    contract = commerce_db().get("contracts", {}).get(str(cid), {})
    if before_status == "offered" and contract.get("status") == "in_transit":
        if toll:
            seller["coins"] = int(seller.get("coins", 0) or 0) - toll
            owner_uid = str(route_item.get("owner"))
            owner = player(owner_uid)
            if owner:
                owner["coins"] = int(owner.get("coins", 0) or 0) + toll
            contract["strait_toll_paid"] = toll
            contract["strait_toll_owner"] = owner_uid
        contract["strait_route"] = route_name
        save()
        send(chat, f"🛳 مسیر دریایی محموله: {route_name}\nعوارض عبور: {toll:,} سکه")
        try:
            send(seller_uid, f"🛳 محموله دریایی از «{route_name}» عبور می‌کند.\nعوارض پرداخت‌شده: {toll:,} سکه")
        except Exception:
            pass



# ================= FATEHAN PRIVATE DIPLOMATIC MESSAGES =================
# افزودن مسیر مستقل پیام خصوصی دیپلماتیک از منوی اصلی؛ سایر قابلیت‌ها حفظ می‌شوند.
_dipmsg_previous_main_menu = main_menu
def main_menu(uid=None):
    rows = _dipmsg_previous_main_menu(uid)
    if not any(
        button.get("callback_data") == "dipmsg_open"
        for row in rows for button in row
    ):
        rows.insert(3, [b("💬 پیام دیپلماتیک", "dipmsg_open")])
    return rows

_dipmsg_previous_callback = process_callback
def process_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    data = query.get("data", "")
    message = query.get("message", {})
    chat = message.get("chat", {}).get("id")

    if data == "dipmsg_open":
        answer(query.get("id"))
        if not player(uid) or not player(uid).get("country"):
            send(chat, "ابتدا کشور خودت را ثبت کن.")
            return
        rows = []
        for target_uid, target in DB.get("players", {}).items():
            if str(target_uid) == uid or not target.get("country"):
                continue
            rows.append([b("🌍 " + str(target.get("country")), "dipmsg_to:" + str(target_uid))])
        rows.append([b("⬅️ بازگشت به منوی اصلی", "home")])
        send(chat, "💬 پیام خصوصی دیپلماتیک\n\nکشور مقصد را انتخاب کن:", rows)
        return

    if data.startswith("dipmsg_to:"):
        target_uid = data.split(":", 1)[1]
        target = DB.get("players", {}).get(target_uid)
        p = player(uid)
        if not p or not p.get("country") or not target or not target.get("country") or target_uid == uid:
            answer(query.get("id"), "کشور مقصد معتبر نیست.")
            return
        p["diplomacy_pending"] = target_uid
        save()
        answer(query.get("id"))
        send(chat, "✉️ پیام خصوصی خود را برای کشور «" + str(target.get("country")) + "» بنویس و ارسال کن:")
        return

    return _dipmsg_previous_callback(query)
# ================= END FATEHAN PRIVATE DIPLOMATIC MESSAGES =================




# FATEHAN MULTI QUANTITY PURCHASE V1
def _qtybuy_execute(p, category, name, quantity):
    catalogs = {
        "eco": (ECONOMY, "buildings"),
        "infra": (INFRA, "infra"),
        "equip": (EQUIPMENT, "equipment"),
        "military": (MILITARY_BUILDINGS, "military_buildings"),
    }

    if category not in catalogs:
        return "دسته خرید نامعتبر است."

    catalog, storage_key = catalogs[category]

    if name not in catalog:
        return "این کالا پیدا نشد."

    if quantity < 1 or quantity > 100000:
        return "تعداد باید بین ۱ تا ۱۰۰٬۰۰۰ باشد."

    if category == "equip":
        equip_category = next(
            (c for c, items in EQUIPMENT_CATEGORIES.items() if name in items),
            None
        )
        if not equip_category:
            return "دسته تجهیزات پیدا نشد."

        required = REQUIRED_BUILDINGS.get(equip_category)
        if required and int(p.get("military_buildings", {}).get(required, 0)) < 1:
            return "ابتدا ساختمان «" + required + "» را بساز."

    price, bonus = catalog[name]
    price = int(price)
    total = price * quantity
    coins = int(p.get("coins", 0))

    if coins < total:
        return (
            "سکه کافی نداری.\n"
            "هزینه کل: " + format(total, ",") + " سکه\n"
            "سکه فعلی: " + format(coins, ",")
        )

    p["coins"] = coins - total
    p.setdefault(storage_key, {})
    p[storage_key][name] = int(p[storage_key].get(name, 0)) + quantity

    if category == "infra":
        p["happiness"] = min(
            100,
            int(p.get("happiness", 50)) + int(bonus) * quantity
        )

    save()

    return (
        "✅ خرید با موفقیت انجام شد.\n"
        "📦 کالا: " + name + "\n"
        "🔢 تعداد خریداری‌شده: " + format(quantity, ",") + "\n"
        "💰 هزینه کل: " + format(total, ",") + " سکه\n"
        "💳 سکه باقی‌مانده: " + format(p["coins"], ",") + "\n"
        "📦 موجودی جدید: " + str(p[storage_key][name])
    )


_qtybuy_old_callback = process_callback

def process_callback(query):
    data = str(query.get("data", ""))
    uid = str(query.get("from", {}).get("id", ""))
    chat = query.get("message", {}).get("chat", {}).get("id")
    cbid = query.get("id")

    prefixes = {
        "buyeco:": "eco",
        "buyinfra:": "infra",
        "buyequip:": "equip",
        "buymilitary:": "military",
    }

    for prefix, category in prefixes.items():
        if data.startswith(prefix):
            p = player(uid)
            name = data[len(prefix):]

            if not p or not chat:
                answer(cbid, "کشور پیدا نشد.")
                return

            catalog = {
                "eco": ECONOMY,
                "infra": INFRA,
                "equip": EQUIPMENT,
                "military": MILITARY_BUILDINGS,
            }[category]

            if name not in catalog:
                answer(cbid, "کالا پیدا نشد.")
                return

            price = int(catalog[name][0])
            coins = int(p.get("coins", 0))
            maximum = coins // price if price > 0 else 0

            p["qtybuy_pending"] = {
                "category": category,
                "name": name
            }
            save()

            answer(cbid)
            send(
                chat,
                "چند تا از این تجهیز میخواهید؟🔅\n"
                "سکه شما: " + format(coins, ",") + "\n"
                "با این سکه میتوانید " + format(maximum, ",") + " تعداد بخرید.",
                [[b("❌ لغو خرید", "qtybuy_cancel")]]
            )
            return

    if data == "qtybuy_cancel":
        p = player(uid)
        if p:
            p.pop("qtybuy_pending", None)
            save()
        answer(cbid, "خرید لغو شد.")
        send(chat, "❌ خرید لغو شد.")
        return

    return _qtybuy_old_callback(query)


_qtybuy_old_message = process_message

def process_message(msg):
    uid = str(msg.get("from", {}).get("id", ""))
    chat = msg.get("chat", {}).get("id")
    text_value = str(msg.get("text") or "").strip()
    p = player(uid)

    if p and p.get("qtybuy_pending"):
        pending = p["qtybuy_pending"]

        if text_value in ("لغو", "انصراف", "/cancel"):
            p.pop("qtybuy_pending", None)
            save()
            send(chat, "❌ خرید لغو شد.")
            return

        normalized = text_value.translate(str.maketrans(
            "۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩",
            "01234567890123456789"
        )).replace(",", "").replace("٬", "").replace(" ", "")

        if not normalized.isdigit():
            send(chat, "لطفاً فقط تعداد موردنظر را به عدد بفرست؛ برای لغو «لغو» را بفرست.")
            return

        quantity = int(normalized)

        if quantity < 1 or quantity > 100000:
            send(chat, "تعداد باید بین ۱ تا ۱۰۰٬۰۰۰ باشد.")
            return

        category = pending["category"]
        name = pending["name"]

        catalogs = {
            "eco": ECONOMY,
            "infra": INFRA,
            "equip": EQUIPMENT,
            "military": MILITARY_BUILDINGS,
        }

        catalog = catalogs.get(category, {})
        if name not in catalog:
            p.pop("qtybuy_pending", None)
            save()
            send(chat, "این کالا دیگر در فروشگاه وجود ندارد.")
            return

        price = int(catalog[name][0])
        maximum = int(p.get("coins", 0)) // price if price > 0 else 0

        if quantity > maximum:
            send(
                chat,
                "❌ سکه کافی نداری.\n"
                "حداکثر تعداد قابل خرید: " + format(maximum, ",") + "\n"
                "لطفاً تعداد کمتری وارد کن."
            )
            return

        p.pop("qtybuy_pending", None)
        save()
        result = _qtybuy_execute(p, category, name, quantity)
        send(chat, result)
        return

    return _qtybuy_old_message(msg)

# پایان اصلاح خرید چندتایی





# ===== FATEHAN SIX NEWS AGENCIES V1 =====

import time as _fn_time
import random as _fn_random
import urllib.request as _fn_request
import json as _fn_json
import os as _fn_os
import secrets as _fn_secrets

FATEHAN_NEWS_AGENCIES = {
    "fatehan": {
        "name": "خبرگزاری فاتحان",
        "tag": "#خبرگزاری_فاتحان",
        "image": "fatehan.png"
    },
    "nabz": {
        "name": "خبرگزاری نبض جهان",
        "tag": "#نبض_جهان",
        "image": "nabz_jahan.png"
    },
    "eghtesad": {
        "name": "خبرگزاری اقتصاد جهانی",
        "tag": "#اقتصاد_جهانی",
        "image": "eghtesad_jahani.png"
    },
    "dideban": {
        "name": "خبرگزاری دیده‌بان",
        "tag": "#دیده_بان_جهان",
        "image": "dideban.png"
    },
    "diplomasi": {
        "name": "خبرگزاری دیپلماسی",
        "tag": "#دیپلماسی_جهان",
        "image": "diplomasi.png"
    },
    "radar": {
        "name": "خبرگزاری رادار",
        "tag": "#رادار_جهان",
        "image": "radar.png"
    }
}



def fatehan_publish_news(agency_key, message):
    agency = FATEHAN_NEWS_AGENCIES.get(str(agency_key))
    if not agency:
        raise ValueError("خبرگزاری معتبر نیست.")

    import os as _os
    import json as _json
    import secrets as _secrets
    import urllib.request as _request

    image_dir = "/app/data/news_images"
    preferred_image = agency.get("image", "fatehan.png")

    # تصویر اختصاصی؛ در صورت نبود، تصویر عمومی
    candidates = [
        _os.path.join(image_dir, preferred_image),
        _os.path.join(image_dir, "radar.png")
        if str(agency_key) == "radar"
        else _os.path.join(image_dir, "fatehan.png")
    ]

    image_path = next(
        (p for p in candidates if _os.path.isfile(p)),
        None
    )

    full_text = (
        str(message).strip()
        + "\n\n"
        + str(agency.get("tag", "#خبرگزاری_فاتحان"))
    )

    image_error = None

    if image_path:
        try:
            with open(image_path, "rb") as f:
                image_bytes = f.read()

            if not image_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
                raise ValueError("تصویر PNG معتبر نیست.")

            boundary = "----FatehanNews" + _secrets.token_hex(12)
            parts = []

            def add_field(name, value):
                parts.append(
                    ("--" + boundary + "\r\n").encode()
                    + (
                        'Content-Disposition: form-data; name="'
                        + name + '"\r\n\r\n'
                        + str(value) + "\r\n"
                    ).encode("utf-8")
                )

            add_field("chat_id", GAME_CHANNEL)
            add_field(
                "caption",
                "📰 " + str(agency.get("name", "خبرگزاری فاتحان"))
            )

            parts.append(
                ("--" + boundary + "\r\n").encode()
                + (
                    'Content-Disposition: form-data; name="photo"; '
                    'filename="news.png"\r\n'
                    "Content-Type: image/png\r\n\r\n"
                ).encode()
                + image_bytes
                + b"\r\n"
            )

            body = (
                b"".join(parts)
                + ("--" + boundary + "--\r\n").encode()
            )

            request = _request.Request(
                BASE + "sendPhoto",
                data=body,
                headers={
                    "Content-Type":
                    "multipart/form-data; boundary=" + boundary
                }
            )

            with _request.urlopen(request, timeout=60) as response:
                result = _json.loads(
                    response.read().decode("utf-8")
                )

            if not result.get("ok"):
                raise RuntimeError(result)

            print("FATEHAN NEWS IMAGE SENT:", agency_key)

        except Exception as e:
            image_error = e
            print("FATEHAN NEWS IMAGE ERROR:", repr(e))

    else:
        print("FATEHAN NEWS IMAGE MISSING:", agency_key)

    # متن کامل همیشه جداگانه ارسال می‌شود
    try:
        text_result = send(GAME_CHANNEL, full_text)
        print("FATEHAN NEWS TEXT SENT:", agency_key)
        return text_result

    except Exception as text_error:
        print("FATEHAN NEWS TEXT ERROR:", repr(text_error))
        raise RuntimeError(
            "FATEHAN NEWS DELIVERY FAILED"
        ) from text_error



_FATEHAN_OPENINGS = [
    "🔴 خبر فوری | منابع خبری از",
    "🚨 گزارش فوری | خبرهایی درباره",
    "⚓ تحولات دریایی | گزارش‌ها از",
    "📡 شبکه خبری فاتحان | منابع از",
    "🌍 گزارش تازه | اطلاعات اولیه درباره",
    "🔴 آخرین خبرها | گزارش‌هایی از",
    "🚨 خبر فوری | شنیده‌شدن گزارش‌هایی از",
    "⚓ گزارش لحظه‌ای | منابع خبری درباره",
    "🌐 تحولات منطقه‌ای | خبرهایی از",
    "📢 اطلاعیه خبری | گزارش‌ها حاکی از"
]

_FATEHAN_INCIDENTS = [
    "وقوع یک انفجار در",
    "شنیده‌شدن صدای انفجار در",
    "وقوع یک حادثه دریایی در",
    "گزارش یک رویداد غیرمنتظره در",
    "انتشار خبرهایی درباره حادثه‌ای در",
    "وقوع انفجاری گزارش‌شده در",
    "ثبت یک حادثه در محدوده",
    "گزارش منابع از رویدادی در",
    "انتشار گزارش اولیه درباره",
    "وقوع یک رویداد نامشخص در"
]

_FATEHAN_VESSELS = [
    "یک نفتکش",
    "یک کشتی تجاری",
    "یک شناور تجاری",
    "یک کشتی باری",
    "یک نفتکش تجاری",
    "یک شناور باری"
]

_FATEHAN_ENDINGS = [
    "جزئیات بیشتر هنوز منتشر نشده است.",
    "علت دقیق حادثه هنوز مشخص نیست.",
    "گزارش‌های تکمیلی متعاقباً منتشر خواهد شد.",
    "اطلاعات اولیه همچنان در حال بررسی است.",
    "وضعیت نهایی حادثه هنوز اعلام نشده است.",
    "منابع خبری در حال پیگیری جزئیات هستند.",
    "تا این لحظه اطلاعات مستقلی منتشر نشده است.",
    "خبرهای تکمیلی پس از تأیید منتشر می‌شوند."
]


def fatehan_make_strait_news(strait_name):
    import random

    state = DB.setdefault("strait_news_state", {})

    news_types = [
        (
            "گزارش اولیه",
            [
                f"گزارش‌هایی از وقوع یک حادثه دریایی در محدوده تنگه {strait_name} منتشر شده است.",
                f"منابع خبری از بروز حادثه برای یک کشتی تجاری در تنگه {strait_name} خبر می‌دهند.",
                f"خبرهای اولیه از ایجاد اختلال در تردد دریایی تنگه {strait_name} حکایت دارند."
            ]
        ),
        (
            "حوادث متعدد",
            [
                f"گزارش‌های متعدد از وقوع چند انفجار و حادثه دریایی در محدوده تنگه {strait_name} منتشر شده است.",
                f"چندین حادثه پیاپی برای شناورهای تجاری در محدوده تنگه {strait_name} گزارش شده است.",
                f"منابع خبری از وقوع چند حادثه هم‌زمان در مسیرهای دریایی تنگه {strait_name} خبر می‌دهند."
            ]
        ),
        (
            "خسارت تجاری",
            [
                f"گزارش‌ها از آسیب‌دیدن چند کشتی تجاری در محدوده تنگه {strait_name} حکایت دارند.",
                f"چند شرکت کشتیرانی از خسارت به محموله‌های تجاری مرتبط با تنگه {strait_name} خبر داده‌اند.",
                f"فعالیت تعدادی از شناورهای تجاری در محدوده تنگه {strait_name} با اختلال روبه‌رو شده است."
            ]
        ),
        (
            "تشدید بحران",
            [
                f"گزارش‌های تازه از افزایش حوادث دریایی در تنگه {strait_name} حکایت دارند.",
                f"وضعیت تردد تجاری در تنگه {strait_name} همچنان بحرانی گزارش می‌شود.",
                f"منابع خبری از ادامه حوادث و افزایش نگرانی شرکت‌های کشتیرانی در تنگه {strait_name} خبر می‌دهند."
            ]
        ),
        (
            "پیامد اقتصادی",
            [
                f"اختلال در تنگه {strait_name} نگرانی‌ها درباره تجارت دریایی و بازار انرژی را افزایش داده است.",
                f"شرکت‌های حمل‌ونقل دریایی در پی حوادث تنگه {strait_name} با افزایش هزینه‌ها روبه‌رو شده‌اند.",
                f"ادامه وضعیت بحرانی تنگه {strait_name} بر روند انتقال کالا و انرژی تأثیر گذاشته است."
            ]
        ),
        (
            "گزارش تکمیلی",
            [
                f"گزارش‌های تکمیلی درباره حوادث تنگه {strait_name} همچنان در حال بررسی است.",
                f"وضعیت کشتی‌های آسیب‌دیده در محدوده تنگه {strait_name} هنوز به‌طور کامل مشخص نشده است.",
                f"اطلاعات تازه درباره خسارت‌های دریایی تنگه {strait_name} در حال جمع‌آوری است."
            ]
        )
    ]

    previous_type = state.get("last_news_type")
    available = [
        item for item in news_types
        if item[0] != previous_type
    ]

    selected_type, messages = random.choice(available)
    headline = random.choice(messages)

    endings = [
        "این گزارش‌ها در چارچوب رویدادهای داستانی بازی منتشر می‌شوند.",
        "جزئیات بیشتر در گزارش‌های بعدی خبرگزاری فاتحان اعلام خواهد شد.",
        "وضعیت این آبراه در خبرهای بعدی بازی پیگیری می‌شود.",
        "خبرگزاری فاتحان گزارش‌های تکمیلی را در ادامه پوشش خواهد داد."
    ]

    state["last_news_type"] = selected_type

    return (
        "🚨 خبر فوری | تحولات آبراه‌های جهان\n\n"
        + "📍 منطقه: " + str(strait_name) + "\n"
        + "📰 موضوع: " + selected_type + "\n\n"
        + headline + "\n\n"
        + random.choice(endings)
    )


def fatehan_strait_news_tick():
    try:
        state = DB.setdefault("strait_news_state", {})
        now = _fn_time.time()
        last = float(state.get("last_publish", now) or now)

        if now - last < 3600:
            return

        # فقط تنگه‌هایی که در همین لحظه بسته هستند
        closed = [
            str(name)
            for name, item in st2_db().items()
            if isinstance(item, dict) and item.get("closed") is True
        ]

        if not closed:
            return

        selected = _fn_random.choice(closed)
        message = fatehan_make_strait_news(selected)

        result = fatehan_publish_news("fatehan", message)

        state["last_publish"] = now
        state["last_strait"] = selected
        state["last_message_id"] = (
            result.get("message_id") if isinstance(result, dict) else None
        )
        state["published_count"] = int(
            state.get("published_count", 0) or 0
        ) + 1
        save()

        print("FATEHAN STRAIT NEWS:", selected)

    except Exception as error:
        print("FATEHAN STRAIT NEWS ERROR:", repr(error))


# اتصال به آخرین نسخه زمان‌بندی؛ زنجیره قبلی حفظ می‌شود.
_fatehan_news_previous_tick = st_daily_tick

def st_daily_tick():
    result = _fatehan_news_previous_tick()
    fatehan_strait_news_tick()
    return result


# ثبت زمان شروع برای جلوگیری از انتشار فوری هنگام نصب
DB.setdefault("strait_news_state", {})
DB["strait_news_state"].setdefault("last_publish", _fn_time.time())
save()

# ===== END FATEHAN SIX NEWS AGENCIES V1 =====





# ===== FATEHAN RADAR SYSTEM V3 =====

import time as _radar_time
import random as _radar_random

FATEHAN_RADARS = {
    "defense": {
        "name": "📡 رادار پدافندی",
        "price": 400
    },
    "early": {
        "name": "📡 رادار خبر زودهنگام",
        "price": 500
    },
    "spy": {
        "name": "🛰️ رادار جاسوسی",
        "price": 600
    },
    "satellite": {
        "name": "🛰️ رادار ماهواره",
        "price": 1000
    }
}

# پنج گروه خبری، هر گروه ۲۰ قالب

_RADAR_OPENINGS = {
    "defense_buy": [
        "گزارش تازه‌ای از تقویت سامانه‌های دفاعی منتشر شد.",
        "یک تحول دفاعی جدید در کشور {country} ثبت شد.",
        "خبرگزاری رادار از خرید یک سامانه پدافندی خبر می‌دهد.",
        "توان دفاعی کشور {country} وارد مرحله تازه‌ای شد.",
        "یک خبر دفاعی از مرکز فرماندهی کشور {country} دریافت شد."
    ],

    "early_buy": [
        "سامانه هشدار زودهنگام در کشور {country} فعال شد.",
        "یک تحول تازه در شبکه هشدار دفاعی ثبت شد.",
        "کشور {country} به سامانه خبر زودهنگام مجهز شد.",
        "گزارش‌ها از راه‌اندازی یک سامانه هشدار جدید حکایت دارند.",
        "مرکز راداری کشور {country} قابلیت تازه‌ای دریافت کرد."
    ],

    "spy_start": [
        "گزارش اختصاصی از آغاز یک مأموریت اطلاعاتی حکایت دارد.",
        "یک مأموریت اطلاعاتی در جهان بازی به ثبت رسید.",
        "خبرگزاری رادار آغاز مأموریتی محرمانه را تأیید می‌کند.",
        "یک کشور مأموریت جمع‌آوری اطلاعات بازی را آغاز کرده است.",
        "تحرکات اطلاعاتی تازه‌ای در بازی ثبت شد."
    ],

    "spy_complete": [
        "گزارش مأموریت اطلاعاتی اکنون آماده شده است.",
        "یک مأموریت جاسوسی پس از چهار ساعت به پایان رسید.",
        "اطلاعات ثبت‌شده از کشور هدف دریافت شده است.",
        "مرکز اطلاعاتی گزارش نهایی مأموریت را دریافت کرد.",
        "خبرگزاری رادار از تکمیل یک مأموریت اطلاعاتی خبر می‌دهد."
    ],

    "satellite": [
        "یک رویداد ماهواره‌ای در کشور {target} ثبت شد.",
        "گزارش تازه‌ای از فعالیت ماهواره‌ای در جهان بازی منتشر شد.",
        "وضعیت افکار عمومی کشور {target} دستخوش تغییر شد.",
        "یک تحول ماهواره‌ای در کشور هدف رخ داد.",
        "مرکز راداری از ثبت یک رویداد ماهواره‌ای خبر داد."
    ]
}

_RADAR_ENDINGS = {
    "defense_buy": [
        "این سامانه به تجهیزات راداری کشور اضافه شد.",
        "خرید جدید در سوابق دفاعی کشور ثبت شده است.",
        "این خبر به‌عنوان یک تحول دفاعی در بازی ثبت شد.",
        "گزارش خرید در شبکه خبری رادار منتشر شد."
    ],

    "early_buy": [
        "قابلیت هشدار زودهنگام به امکانات کشور اضافه شد.",
        "سامانه جدید در سوابق راداری کشور ثبت شده است.",
        "این تحول در پرونده دفاعی کشور ثبت شد.",
        "خبر فعال‌سازی سامانه در شبکه رادار منتشر شد."
    ],

    "spy_start": [
        "کشور هدف: {target}. نتیجه پس از چهار ساعت مشخص می‌شود.",
        "مقصد مأموریت: {target}. گزارش نهایی پس از پایان مأموریت آماده خواهد شد.",
        "کشور هدف در پرونده مأموریت ثبت شد: {target}.",
        "گزارش نهایی این مأموریت پس از چهار ساعت در دسترس خواهد بود."
    ],

    "spy_complete": [
        "کشور هدف: {target}. گزارش فقط شامل اطلاعات ثبت‌شده در بازی است.",
        "پرونده کشور هدف: {target}. مأموریت تکمیل شد.",
        "اطلاعات بازی درباره {target} برای آغازکننده مأموریت ارسال شد.",
        "گزارش مربوط به کشور {target} آماده و تحویل داده شد."
    ],

    "satellite": [
        "کشور هدف: {target}. رضایت عمومی آن ۲۰ واحد درصد کاهش یافت.",
        "رضایت عمومی کشور {target} بیست واحد درصد کمتر شد.",
        "تغییر رضایت عمومی کشور {target} در بازی ثبت شد.",
        "گزارش این رویداد برای کشور {target} ثبت شد."
    ]
}

RADAR_NEWS_TEMPLATES = {
    kind: [
        opening + "\n" + ending
        for opening in openings
        for ending in _RADAR_ENDINGS[kind]
    ]
    for kind, openings in _RADAR_OPENINGS.items()
}


def radar_inventory(p):
    inventory = p.setdefault("radars", {})
    for key in FATEHAN_RADARS:
        inventory.setdefault(key, 0)
    return inventory


def radar_publish_operation(
    kind, country="", target="", event_id=None
):
    if kind not in RADAR_NEWS_TEMPLATES:
        return

    state = DB.setdefault("radar_news_state", {})
    published = state.setdefault("published_events", {})

    if event_id is None:
        event_id = str(_radar_time.time_ns())

    event_id = str(event_id)

    if event_id in published:
        return

    last = state.setdefault("last_templates", {})
    templates = RADAR_NEWS_TEMPLATES[kind]

    available = [
        i for i in range(len(templates))
        if i != last.get(kind)
    ]

    selected = _radar_random.choice(
        available or list(range(len(templates)))
    )

    last[kind] = selected

    message = (
        "📡 خبرگزاری رادار | گزارش عملیات\n"
        "━━━━━━━━━━━━━━━━━━\n"
        + templates[selected].format(
            country=str(country or "نامشخص"),
            target=str(target or "نامشخص")
        )
        + "\n━━━━━━━━━━━━━━━━━━"
    )

    try:
        fatehan_publish_news("radar", message)

        published[event_id] = {
            "type": kind,
            "time": _radar_time.time()
        }

        if len(published) > 1000:
            oldest = sorted(
                published,
                key=lambda k: published[k].get("time", 0)
            )[:200]

            for old_id in oldest:
                published.pop(old_id, None)

        save()
        print("RADAR NEWS:", kind)

    except Exception as error:
        print("RADAR NEWS ERROR:", repr(error))


def radar_report(target):
    return (
        "🛰️ گزارش اطلاعاتی رادار\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "🌍 کشور: "
        + str(target.get("country", "نامشخص"))
        + "\n💰 موجودی بازی: "
        + format(int(target.get("coins", 0) or 0), ",")
        + " سکه\n😊 رضایت عمومی: "
        + str(target.get("happiness", 50))
        + "\n⭐ سطح کشور: "
        + str(target.get("level", 1))
        + "\n━━━━━━━━━━━━━━━━━━\n"
        "این گزارش فقط از اطلاعات ذخیره‌شده در بازی تهیه شده است."
    )


def radar_panel(chat, p):
    inventory = radar_inventory(p)
    rows = []

    for key, item in FATEHAN_RADARS.items():
        count = int(inventory.get(key, 0) or 0)

        status = (
            "خریداری شده"
            if count
            else format(item["price"], ",") + " سکه"
        )

        rows.append([
            b(item["name"] + " | " + status, "radar_buy:" + key)
        ])

    rows.append([
        b("📋 مأموریت‌های جاسوسی", "radar_missions")
    ])

    rows.append([
        b("⬅️ منوی اصلی", "radar_back")
    ])

    send(
        chat,
        "📡 مرکز راداری کشور\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💰 موجودی: "
        + format(int(p.get("coins", 0) or 0), ",")
        + " سکه\n\n"
        "رادار موردنظر را انتخاب کن:\n\n"
        "📡 پدافندی: ۴۰۰ سکه\n"
        "📡 خبر زودهنگام: ۵۰۰ سکه\n"
        "🛰️ جاسوسی: ۶۰۰ سکه\n"
        "🛰️ ماهواره: ۱۰۰۰ سکه",
        rows
    )


def radar_country_list(chat, uid, action):
    rows = []

    for target_uid, target in DB.get("players", {}).items():
        if str(target_uid) == str(uid):
            continue

        if (
            not isinstance(target, dict)
            or not target.get("country")
        ):
            continue

        rows.append([
            b(
                "🌍 " + str(target.get("country")),
                "radar_target:" + action + ":" + str(target_uid)
            )
        ])

    rows.append([
        b("⬅️ بازگشت", "radar_open")
    ])

    send(chat, "کشور هدف را انتخاب کن:", rows)


def radar_complete_missions():
    now = _radar_time.time()
    changed = False

    for uid, p in DB.get("players", {}).items():
        if not isinstance(p, dict):
            continue

        missions = p.setdefault("radar_spy_missions", {})

        for mission_id, mission in list(missions.items()):
            if mission.get("status") != "pending":
                continue

            if now < float(mission.get("finish_at", 0)):
                continue

            target_uid = str(mission.get("target_uid", ""))
            target = DB.get("players", {}).get(target_uid)

            target_country = str(
                mission.get("target_country", "نامشخص")
            )

            if not target or not target.get("country"):
                mission["status"] = "failed"
                mission["result"] = (
                    "کشور هدف دیگر در بازی موجود نیست."
                )
            else:
                mission["status"] = "completed"
                mission["result"] = radar_report(target)
                target_country = str(target.get("country"))

            mission["completed_at"] = now
            changed = True

            radar_publish_operation(
                "spy_complete",
                country=str(p.get("country", "نامشخص")),
                target=target_country,
                event_id="spy_complete_" + str(uid) + "_" + str(mission_id)
            )

            try:
                send(uid, mission["result"])
            except Exception as error:
                print("RADAR REPORT DELIVERY ERROR:", repr(error))

    if changed:
        save()


def radar_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    data = str(query.get("data", ""))
    chat = query.get("message", {}).get("chat", {}).get("id")
    cbid = query.get("id")

    if data != "radar_open" and not data.startswith("radar_"):
        return False

    p = player(uid)

    if not p or not p.get("country") or not chat:
        answer(cbid, "ابتدا کشور خودت را ثبت کن.")
        return True

    if data in ("radar_open", "radar_back"):
        answer(cbid)

        if data == "radar_back":
            send(chat, "منوی اصلی:", main_menu(uid))
        else:
            radar_panel(chat, p)

        return True

    if data.startswith("radar_buy:"):
        key = data.split(":", 1)[1]

        if key not in FATEHAN_RADARS:
            answer(cbid, "رادار نامعتبر است.")
            return True

        inventory = radar_inventory(p)

        if int(inventory.get(key, 0) or 0) >= 1:
            answer(cbid, "این رادار را قبلاً خریداری کرده‌ای.")
            return True

        item = FATEHAN_RADARS[key]
        price = int(item["price"])

        if int(p.get("coins", 0) or 0) < price:
            answer(cbid, "سکه کافی نداری.")
            return True

        p["coins"] = int(p.get("coins", 0) or 0) - price
        inventory[key] = 1
        save()

        country = str(p.get("country", "نامشخص"))

        if key == "defense":
            radar_publish_operation(
                "defense_buy",
                country=country,
                event_id="defense_buy_" + uid
            )
            send(chat, "📡 رادار پدافندی خریداری شد.")

        elif key == "early":
            radar_publish_operation(
                "early_buy",
                country=country,
                event_id="early_buy_" + uid
            )
            send(chat, "📡 رادار خبر زودهنگام خریداری شد.")

        elif key == "spy":
            send(
                chat,
                "🛰️ رادار جاسوسی خریداری شد.\n"
                "هزینه هر مأموریت: ۴۰۰۰ سکه\n"
                "مدت مأموریت: ۴ ساعت",
                [
                    [b("🎯 شروع مأموریت جاسوسی", "radar_spy_start")],
                    [b("⬅️ بازگشت", "radar_open")]
                ]
            )

        elif key == "satellite":
            p["radar_satellite_pending"] = True
            save()
            radar_country_list(chat, uid, "satellite")

        return True

    if data == "radar_spy_start":
        if int(radar_inventory(p).get("spy", 0) or 0) < 1:
            answer(cbid, "ابتدا رادار جاسوسی را خریداری کن.")
            return True

        answer(cbid)
        radar_country_list(chat, uid, "spy")
        return True

    if data.startswith("radar_target:"):
        parts = data.split(":", 2)

        if len(parts) != 3:
            answer(cbid, "درخواست نامعتبر است.")
            return True

        action, target_uid = parts[1], parts[2]
        target = DB.get("players", {}).get(target_uid)

        if (
            not target
            or not target.get("country")
            or target_uid == uid
        ):
            answer(cbid, "کشور هدف معتبر نیست.")
            return True

        target_country = str(target.get("country"))

        if action == "spy":
            if int(radar_inventory(p).get("spy", 0) or 0) < 1:
                answer(cbid, "رادار جاسوسی خریداری نشده است.")
                return True

            cost = 4000

            if int(p.get("coins", 0) or 0) < cost:
                answer(cbid, "برای این مأموریت ۴۰۰۰ سکه لازم داری.")
                return True

            p["coins"] = int(p.get("coins", 0) or 0) - cost

            mission_id = str(_radar_time.time_ns())

            p.setdefault("radar_spy_missions", {})[mission_id] = {
                "target_uid": target_uid,
                "target_country": target_country,
                "started_at": _radar_time.time(),
                "finish_at": _radar_time.time() + 4 * 60 * 60,
                "status": "pending"
            }

            save()

            radar_publish_operation(
                "spy_start",
                country=str(p.get("country", "نامشخص")),
                target=target_country,
                event_id="spy_start_" + uid + "_" + mission_id
            )

            answer(cbid, "مأموریت ثبت شد.")

            send(
                chat,
                "✅ مأموریت جاسوسی آغاز شد.\n"
                "🌍 کشور هدف: " + target_country + "\n"
                "💰 هزینه: ۴۰۰۰ سکه\n"
                "⏳ گزارش پس از ۴ ساعت ارسال می‌شود."
            )

            return True

        if action == "satellite":
            if not p.pop("radar_satellite_pending", False):
                answer(cbid, "ابتدا رادار ماهواره را خریداری کن.")
                return True

            old = max(
                0,
                min(100, int(target.get("happiness", 50) or 0))
            )

            target["happiness"] = max(0, old - 20)

            p.setdefault("radar_satellite_history", []).append({
                "target_uid": target_uid,
                "time": _radar_time.time()
            })

            save()

            radar_publish_operation(
                "satellite",
                country=str(p.get("country", "نامشخص")),
                target=target_country,
                event_id="satellite_" + uid + "_" + str(_radar_time.time_ns())
            )

            answer(cbid, "عملیات ماهواره‌ای ثبت شد.")

            send(
                chat,
                "🛰️ رویداد ماهواره‌ای در کشور «"
                + target_country
                + "» ثبت شد.\nرضایت عمومی از "
                + str(old)
                + "% به "
                + str(target["happiness"])
                + "% رسید."
            )

            try:
                send(
                    target_uid,
                    "📰 یک رویداد ماهواره‌ای در کشور شما ثبت شد.\n"
                    "رضایت عمومی کشور ۲۰ واحد درصد کاهش یافت."
                )
            except Exception as error:
                print("RADAR SATELLITE NOTICE ERROR:", repr(error))

            return True

    if data == "radar_missions":
        missions = p.setdefault("radar_spy_missions", {})
        rows = []

        for mission_id, mission in missions.items():
            status = (
                "⏳ در انتظار گزارش"
                if mission.get("status") == "pending"
                else "✅ تکمیل‌شده"
                if mission.get("status") == "completed"
                else "❌ ناموفق"
            )

            rows.append([
                b(status, "radar_open")
            ])

        rows.append([
            b("⬅️ بازگشت", "radar_open")
        ])

        answer(cbid)
        send(chat, "📋 وضعیت مأموریت‌های جاسوسی:", rows)
        return True

    answer(cbid, "درخواست راداری نامعتبر است.")
    return True


# اتصال به آخرین منوی اصلی؛ دکمه‌های قبلی حفظ می‌شوند.

_radar_previous_main_menu = main_menu

def main_menu(uid=None):
    rows = _radar_previous_main_menu(uid)

    if not any(
        item.get("callback_data") == "radar_open"
        for row in rows
        for item in row
    ):
        rows.insert(3, [
            b("📡 راداری", "radar_open")
        ])

    return rows


# اتصال به آخرین پردازشگر callback؛ سایر دکمه‌ها حفظ می‌شوند.

_radar_previous_callback = process_callback

def process_callback(query):
    if radar_callback(query):
        return

    return _radar_previous_callback(query)


# اتصال به آخرین زمان‌بندی؛ زمان‌بندی قبلی حفظ می‌شود.

_radar_previous_tick = st_daily_tick

def st_daily_tick():
    result = _radar_previous_tick()

    try:
        radar_complete_missions()
    except Exception as error:
        print("RADAR MISSION TICK ERROR:", repr(error))

    return result


print("FATEHAN RADAR SYSTEM V3 LOADED")
print(
    "Radar news templates:",
    sum(len(v) for v in RADAR_NEWS_TEMPLATES.values())
)

# ===== END FATEHAN RADAR SYSTEM V3 =====






# ===== FATEHAN_COUNTRY_LIFE_SYSTEM V1 =====

# جان اولیه برای بازیکنان جدید و قدیمی
_life_previous_new_player = new_player
def new_player(uid, country):
    uid = str(uid)
    resets = DB.setdefault("country_defeat_resets", {})
    pending = resets.get(uid)
    if pending:
        remaining = int(pending.get("reset_at", 0)) - int(time.time())
        if remaining > 0:
            return False
        resets.pop(uid, None)
        DB.setdefault("players", {}).pop(uid, None)
        save()

    result = _life_previous_new_player(uid, country)
    if result:
        p = player(uid)
        if p is not None:
            p.setdefault("country_life", 500000)
            save()
    return result


# نمایش جان در اطلاعات کشور
_life_previous_country_info = country_info
def country_info(p):
    result = _life_previous_country_info(p)
    life = max(0, int(p.get("country_life", 500000) or 0))
    result += "\n❤️ جان کشور: " + format(life, ",") + " / 500,000"
    return result


# مدیریت پایان مهلت دو ساعته
def country_defeat_reset_tick():
    now = int(time.time())
    resets = DB.setdefault("country_defeat_resets", {})
    changed = False

    for uid, item in list(resets.items()):
        reset_at = int(item.get("reset_at", 0) or 0)
        if reset_at and reset_at <= now:
            resets.pop(uid, None)
            DB.setdefault("players", {}).pop(str(uid), None)
            changed = True
            try:
                send(
                    str(uid),
                    "⏳ دو ساعت به پایان رسید. اطلاعات کشور قبلی ریست شد؛ "
                    "اکنون می‌توانی با /start کشور تازه‌ای بسازی."
                )
            except Exception as error:
                print("Country defeat reset notification error:", repr(error))

    if changed:
        save()


# جلوگیری از شروع دوباره پیش از پایان مهلت
_life_previous_process_message = process_message
def process_message(msg):
    uid = str(msg.get("from", {}).get("id", ""))
    chat = msg.get("chat", {}).get("id")
    resets = DB.setdefault("country_defeat_resets", {})
    pending = resets.get(uid)

    if pending:
        remaining = int(pending.get("reset_at", 0) or 0) - int(time.time())
        if remaining > 0:
            hours, remainder = divmod(remaining, 3600)
            minutes = remainder // 60
            send(
                chat,
                "⏳ هنوز مهلت دو ساعته ریست کشور تمام نشده است.\n"
                "زمان باقی‌مانده: "
                + str(hours) + " ساعت و " + str(minutes) + " دقیقه"
            )
            return
        resets.pop(uid, None)
        DB.setdefault("players", {}).pop(uid, None)
        save()

    return _life_previous_process_message(msg)


# اتصال بررسی ریست به زمان‌بندی اصلی بازی
_life_previous_daily_tick = st_daily_tick
def st_daily_tick():
    result = _life_previous_daily_tick()
    try:
        country_defeat_reset_tick()
    except Exception as error:
        print("COUNTRY LIFE RESET TICK ERROR:", repr(error))
    return result


# مقداردهی جان برای همه کشورهای موجود
for _life_uid, _life_player in DB.setdefault("players", {}).items():
    _life_player.setdefault("country_life", 500000)

save()


# ===== FATEHAN OIL NEWS AGENCY SYSTEM V1 =====

# پیدا کردن خبرگزاری اقتصاد جهانی از روی هشتگ ثبت‌شده
_FATEHAN_ECONOMY_AGENCY_KEY = next(
    (
        key for key, agency in FATEHAN_NEWS_AGENCIES.items()
        if agency.get("tag") == "#اقتصاد_جهانی"
    ),
    None
)

if _FATEHAN_ECONOMY_AGENCY_KEY is None:
    raise RuntimeError("خبرگزاری اقتصاد جهانی در فهرست خبرگزاری‌ها پیدا نشد.")

_fatehan_oil_previous_update = st_oil_update

def st_oil_update():
    state = DB.setdefault("oil_state", {})
    old_date = str(state.get("date", ""))
    result = _fatehan_oil_previous_update()

    state = DB.setdefault("oil_state", {})
    today = str(state.get("date", st_date()))

    try:
        current_price = round(float(state.get("price", 100)), 2)
    except Exception:
        current_price = 100.0

    # در اولین اجرای هر روز، قیمت مبنا ثبت می‌شود.
    if state.get("price_news_date") != today:
        state["price_news_date"] = today
        state["price_news_price"] = current_price
        save()
        return result

    try:
        previous_price = round(
            float(state.get("price_news_price", current_price)), 2
        )
    except Exception:
        previous_price = current_price

    if current_price == previous_price:
        return result

    difference = round(abs(current_price - previous_price), 2)
    closed = st_closed_count()

    if current_price > previous_price:
        headline = "📈 افزایش قیمت جهانی نفت"
        status = "قیمت نفت در بازار جهانی افزایش یافت."
        change_text = "میزان افزایش: " + format(difference, ",") + " واحد"
        reason = (
            "تعداد آبراه‌های بسته: " + str(closed)
            + "\nافزایش محدودیت عبورومرور دریایی بر بازار نفت تأثیر گذاشته است."
        )
    else:
        headline = "📉 کاهش قیمت جهانی نفت"
        status = "قیمت نفت در بازار جهانی کاهش یافت."
        change_text = "میزان کاهش: " + format(difference, ",") + " واحد"
        reason = (
            "تعداد آبراه‌های بسته: " + str(closed)
            + "\nکاهش قیمت در بازار نفت ثبت شده است."
        )

    news = (
        "🛢️ " + headline + "\n\n"
        + status + "\n\n"
        + "💰 قیمت قبلی: " + format(previous_price, ",") + " واحد\n"
        + "💰 قیمت جدید: " + format(current_price, ",") + " واحد\n"
        + "📊 " + change_text + "\n\n"
        + reason + "\n\n"
        + "━━━━━━━━━━━━━━━━━━\n"
        + "📰 خبرگزاری اقتصاد جهانی"
    )

    try:
        fatehan_publish_news(_FATEHAN_ECONOMY_AGENCY_KEY, news)
        state["price_news_price"] = current_price
        save()
        print("Oil price change news published:", previous_price, current_price)
    except Exception as error:
        print("Oil price news error:", repr(error))

    return result


# ===== GOUDARZI ADMIN TOOLS + GIFT EQUIPMENT FIX V1 =====
DB.setdefault("blocked_users", [])

def _goud_admin_ok(uid):
    return admin(uid) and str(uid) in ADMIN_SESSIONS

def _goud_user_rows(action):
    rows = []
    blocked = set(str(x) for x in DB.setdefault("blocked_users", []))
    for target_uid, target in DB.get("players", {}).items():
        if target.get("country"):
            icon = "🚫 " if str(target_uid) in blocked else "🌍 "
            rows.append([b(icon + str(target.get("country")) + " | " + str(target_uid),
                           action + ":" + str(target_uid))])
    rows.append([b("⬅️ بازگشت به مدیریت", "goud_admin_back")])
    return rows

def _goud_redeem_gift(chat, uid, p, raw_code):
    code = str(raw_code).strip().upper()
    gift = DB.get("gift_codes", {}).get(code)
    if not isinstance(gift, dict):
        send(chat, "❌ کد هدیه معتبر نیست.")
        return True
    used = p.get("used_gifts", [])
    if not isinstance(used, list):
        used = []
        p["used_gifts"] = used
    if code in used:
        send(chat, "⚠️ این کد را قبلاً استفاده کرده‌ای.")
        return True
    try:
        if int(gift.get("used", 0) or 0) >= int(gift.get("max_uses", 0) or 0):
            send(chat, "❌ ظرفیت استفاده از این کد تمام شده است.")
            return True
        coins = max(0, int(gift.get("coins", 0) or 0))
    except (TypeError, ValueError):
        send(chat, "❌ اطلاعات کد هدیه نامعتبر است.")
        return True

    normal_names = {
        str(item).strip()
        for category_items in EQUIPMENT_CATEGORIES.values()
        for item in category_items
    }
    normal_raw = gift.get("equipment", {})
    if not isinstance(normal_raw, dict):
        normal_raw = {}
    legacy_normal = gift.get("normal_equipment", {})
    if isinstance(legacy_normal, dict):
        normal_raw = {**normal_raw, **legacy_normal}

    valid_normal = {}
    for name, amount in normal_raw.items():
        name = str(name).strip()
        try:
            count = int(amount)
        except (TypeError, ValueError):
            continue
        if name in normal_names and count > 0:
            valid_normal[name] = valid_normal.get(name, 0) + count

    vip_raw = gift.get("vip_equipment", {})
    if not isinstance(vip_raw, dict):
        vip_raw = {}
    valid_vip = {}
    for name, amount in vip_raw.items():
        name = str(name).strip()
        try:
            count = int(amount)
        except (TypeError, ValueError):
            continue
        if name in VIP_STORE and count > 0:
            valid_vip[name] = valid_vip.get(name, 0) + count

    if coins <= 0 and not valid_normal and not valid_vip:
        send(chat, "❌ این کد هدیه جایزه معتبر ندارد.")
        return True
    if coins:
        p["coins"] = int(p.get("coins", 0) or 0) + coins
    if valid_normal:
        inventory = p.setdefault("equipment", {})
        if not isinstance(inventory, dict):
            inventory = {}
            p["equipment"] = inventory
        for name, count in valid_normal.items():
            inventory[name] = int(inventory.get(name, 0) or 0) + count
    for name, count in valid_vip.items():
        set_vip_count(p, name, vip_count(p, name) + count)

    used.append(code)
    gift["used"] = int(gift.get("used", 0) or 0) + 1
    p.pop("social_state", None)
    social_save()
    result = ["🎉 کد هدیه با موفقیت ثبت شد!", ""]
    if coins:
        result.append("🪙 سکه دریافتی: " + format(coins, ","))
    if valid_normal:
        result.append("🎒 تجهیزات عادی:")
        result.extend("• " + name + " × " + str(count) for name, count in valid_normal.items())
    if valid_vip:
        result.append("✨ تجهیزات ویژه VIP:")
        result.extend("• " + name + " × " + str(count) for name, count in valid_vip.items())
    send(chat, "\n".join(result))
    return True

_goud_previous_process_message = process_message
def process_message(msg):
    uid = str(msg.get("from", {}).get("id", ""))
    chat = msg.get("chat", {}).get("id")
    text_value = str(msg.get("text") or "").strip()
    p = player(uid)

    if uid != ADMIN_ID and uid in set(str(x) for x in DB.setdefault("blocked_users", [])):
        if chat:
            send(chat, "🚫 دسترسی تو به ربات توسط مدیریت مسدود شده است.")
        return

    if p and p.get("social_state") == "gift" and chat:
        if _goud_redeem_gift(chat, uid, p, text_value):
            return

    if _goud_admin_ok(uid):
        state = DB.setdefault("social_admin_state", {}).get(uid, {})
        if state.get("type") == "goud_dm":
            target_uid = str(state.get("target", ""))
            target = player(target_uid)
            if not target:
                DB["social_admin_state"].pop(uid, None)
                social_save()
                send(chat, "❌ کاربر دیگر در بازی وجود ندارد.")
                return
            if not text_value:
                send(chat, "متن پیام خالی است؛ دوباره پیام را بفرست.")
                return
            try:
                send(target_uid, "📩 پیام مدیریت بازی\n\n" + text_value)
                DB["social_admin_state"].pop(uid, None)
                social_save()
                send(chat, "✅ پیام برای کشور «" + str(target.get("country", "نامشخص")) + "» ارسال شد.")
            except Exception as error:
                print("Admin direct message error:", repr(error))
                send(chat, "❌ ارسال پیام ناموفق بود؛ وضعیت ارسال حفظ شد.")
            return

        if state.get("type") == "goud_global_coins":
            if not text_value.isdigit() or int(text_value) < 1:
                send(chat, "مقدار سکه باید عدد مثبت باشد.")
                return
            amount = int(text_value)
            if amount > 1000000000:
                send(chat, "حداکثر مقدار مجاز برای هر کشور ۱٬۰۰۰٬۰۰۰٬۰۰۰ سکه است.")
                return
            count = 0
            targets = []
            for target_uid, target in DB.get("players", {}).items():
                if target.get("country"):
                    target["coins"] = int(target.get("coins", 0) or 0) + amount
                    targets.append(str(target_uid))
                    count += 1
            DB["social_admin_state"].pop(uid, None)
            social_save()
            for target_uid in targets:
                try:
                    send(target_uid, "🎁 هدیه همگانی مدیریت\n\n🪙 " + format(amount, ",") + " سکه به خزانه کشورت اضافه شد.")
                except Exception as error:
                    print("Global coins notice error:", repr(error))
            send(chat, "✅ به " + str(count) + " کشور، هرکدام " + format(amount, ",") + " سکه اضافه شد.")
            return

    return _goud_previous_process_message(msg)

_goud_previous_process_callback = process_callback
def process_callback(query):
    uid = str(query.get("from", {}).get("id", ""))
    cbid = query.get("id")
    data = str(query.get("data", ""))
    chat = query.get("message", {}).get("chat", {}).get("id")

    if uid != ADMIN_ID and uid in set(str(x) for x in DB.setdefault("blocked_users", [])):
        answer(cbid, "🚫 دسترسی تو به ربات مسدود شده است.")
        return

    # لغو قطعی حالت انتظار کد هدیه هنگام بازگشت به خانه
    if data == "home":
        current_player = player(uid)
        if current_player and current_player.get("social_state") == "gift":
            current_player.pop("social_state", None)
            social_save()

    if data in ("goud_admin_message", "goud_admin_global_coins", "goud_admin_block",
                "goud_admin_back") or data.startswith(("goud_dm_user:", "goud_block_user:")):
        if not _goud_admin_ok(uid):
            answer(cbid, "ابتدا به‌عنوان مدیر وارد شو.")
            return
        if data == "goud_admin_back":
            answer(cbid)
            send_admin_panel(chat)
            return
        if data == "goud_admin_message":
            answer(cbid)
            send(chat, "💬 کاربر موردنظر را برای ارسال پیام انتخاب کن:", _goud_user_rows("goud_dm_user"))
            return
        if data.startswith("goud_dm_user:"):
            target_uid = data.split(":", 1)[1]
            if not player(target_uid):
                answer(cbid, "کاربر پیدا نشد.")
                return
            DB.setdefault("social_admin_state", {})[uid] = {"type": "goud_dm", "target": target_uid}
            social_save()
            answer(cbid)
            send(chat, "✍️ متن پیامی را که می‌خواهی برای این کاربر ارسال شود بفرست:")
            return
        if data == "goud_admin_global_coins":
            DB.setdefault("social_admin_state", {})[uid] = {"type": "goud_global_coins"}
            social_save()
            answer(cbid)
            send(chat, "🪙 مقدار سکه‌ای را وارد کن که به همه کشورها اضافه شود:")
            return
        if data == "goud_admin_block":
            answer(cbid)
            send(chat, "🚫 کاربر را برای مسدودسازی یا رفع مسدودی انتخاب کن:", _goud_user_rows("goud_block_user"))
            return
        if data.startswith("goud_block_user:"):
            target_uid = data.split(":", 1)[1]
            if target_uid == ADMIN_ID:
                answer(cbid, "مدیر اصلی قابل مسدودسازی نیست.")
                return
            if not player(target_uid):
                answer(cbid, "کاربر پیدا نشد.")
                return
            blocked = DB.setdefault("blocked_users", [])
            if target_uid in [str(x) for x in blocked]:
                DB["blocked_users"] = [str(x) for x in blocked if str(x) != target_uid]
                status = "رفع مسدودی شد"
            else:
                blocked.append(target_uid)
                status = "مسدود شد"
            social_save()
            answer(cbid, status)
            send(chat, "✅ کاربر " + target_uid + " " + status + ".", _goud_user_rows("goud_block_user"))
            return
    return _goud_previous_process_callback(query)

# ===== END GOUDARZI ADMIN TOOLS + GIFT EQUIPMENT FIX V1 =====


if __name__ == "__main__":
    main()
