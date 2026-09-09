# Audio Output — Windows Sidebar Gadget

کنترل دستگاه خروجی صوتی فعال (Output Device) در سایدبار ویندوز — مخصوص [GadgetPack / 8GadgetPack](https://gadgetpack.net) روی Windows 10/11.

**امکانات:**
- سوییچ سریع بین دستگاه‌های پخش (کلیک روی آیکون یا نام دستگاه)
- کنترل ولوم (درگ روی نوار / اسکرول ماوس)
- میوت (کلیک روی آیکون کوچک) + نمایش وضعیت
- دابل‌کلیک روی اسپیکر = باز کردن میکسر ویندوز (sndvol)
- Flyout با لیست کامل دستگاه‌ها
- تنظیمات: ۱۰ تم رنگی، ۱۳ رنگ Accent مستقل، ۳ سایز، ۴ سطح گردی گوشه، فاصله Refresh (۱-۱۰s)
- پس‌زمینه شفاف واقعی (g:background) — تم Glass نیمه‌شفاف

## ساختار
```
AudioSwitch\AudioSwitch.exe   ← helper (نصب در %LOCALAPPDATA%\AudioSwitch)
  set N | vol N | mute | list ← دستورات؛ خروجی state به %TEMP%\audioswitch_out.txt (UTF-16)
gadget\                        ← سورس گجت (HTML/JS/CSS + ۱۵۰ تصویر از پیش رندرشده)
```

## نصب
1. Helper: `AudioSwitch.exe` را در `%LOCALAPPDATA%\AudioSwitch\` کپی کنید.
2. گجت: فایل `AudioOutput_v5.gadget` را دابل‌کلیک کنید و Install بزنید (سایدبار باید در حال اجرا باشد).

Helper با .NET Framework 4.x کامپایل می‌شود (فقط csc.exe لازم است):
```
csc /out:AudioSwitch.exe AudioSwitch.cs
```

## نکته‌های فنی (سراغ نروید مگر لازم شد)
- موتور رندر سایدبار = IE legacy: بدون `border-radius`، بدون `rgba` → گوشه‌ها با PNG از پیش رندرشده.
- `<g:background>` برای شفافیت واقعی روی دسکتاپ.
- `Settings.writeString/readString` (نه `write/read` — دو store جدا هستند!).
- فایل‌های JS باید UTF-8 BOM + CRLF باشند؛ رشته‌های مسیر با `\\` دوبل.
- probeهای append-mode (`OpenTextFile(...,8,...,-1)`) روی فایل موجود fail بی‌صداست — بازنویسی کنید یا از cscript تست نکنید چون رفتار متفاوتی دارد.
