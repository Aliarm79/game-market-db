# 🎮 GameRank DB — رتبه‌بندی و تحلیل بازی‌ها

یک ابزار متن‌باز که **۲۲۵ بازی ویدیویی** رو با این معیارها جمع، ذخیره و تحلیل می‌کنه:

- ⭐ **امتیاز Metacritic** (نقد منتقدان)
- ⏱ **مدت‌زمان** از HowLongToBeat (`all_styles`, `main_story`, `main_extra`, `completionist`)
- 📅 **سال انتشار**

داده‌ها در یک **پایگاه‌داده SQLite** ذخیره می‌شن و با یک رابط CLI می‌تونی جستجو، فیلتر و رتبه‌بندی کنی.

---

## ✨ امکانات

- پرس‌وجوی سریع روی ۲۲۵ بازی
- دستورات CLI: `top`, `longest`, `search`, `above`, `stats`
- پایگاه SQLite پایدار (seed چندباره امن)
- داده واقعی از Metacritic + HowLongToBeat
- گزارش‌سازی به اکسل / PowerPoint / JSON

## 🚀 شروع سریع

```bash
# پیش‌نیاز
python3 -m pip install -r requirements.txt

# ساخت پایگاه‌داده (داده‌ها در data/ هستند)
python3 games_db.py seed

# پرس‌وجو
python3 games_db.py top 10
python3 games_db.py search "witcher"
python3 games_db.py above 90
python3 games_db.py stats
```

## 🔧 دستورات

| دستور | شرح |
|-------|------|
| `top <n>` | برترین بازی‌ها بر اساس امتیاز |
| `longest <n>` | طولانی‌ترین بازی‌ها بر اساس زمان |
| `search <term>` | جستجوی نام |
| `above <score>` | بازی‌های با امتیاز ≥ نمره |
| `stats` | آمار پایگاه‌داده |# Test change
