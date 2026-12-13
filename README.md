# 🔑 Smart Password Generator

Güclü, təhlükəsiz və yadda qalan şifrələr yaradan modern CLI aləti.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

## Xüsusiyyətlər

- ✅ **Tam təhlükəsiz** — `secrets` modulundan istifadə edir (kriptografik cəhətdən güclü)
- 🎯 Hər kateqoriyadan (böyük hərf, kiçik hərf, rəqəm, simvol) minimum bir karakter təmin edir
- 🛡️ Oxşar əlifləri (0, O, l, 1, I) çıxarma seçimi
- 📊 Şifrənin güclülük qiymətləndirməsi
- 📦 Heç bir əlavə paket tələb etmir (yalnız Python standart kitabxanası)

## Quraşdırma

```bash
git clone https://github.com/Renat367/smart-password-generator.git
cd smart-password-generator
```

Python 3.8+ kifayətdir. Əlavə paket lazım deyil.

## İstifadə

### Əsas istifadə

```bash
python password_generator.py
```

### Seçimlər

```bash
# 20 simvolluq şifrə
python password_generator.py -l 20

# 5 ədəd şifrə yarat
python password_generator.py -n 5

# Simvollarsız şifrə
python password_generator.py --no-symbols

# Oxşar əlifləri çıxar
python password_generator.py --exclude-ambiguous

# Hamısı birlikdə
python password_generator.py -l 18 -n 3 --exclude-ambiguous
```

### Kömək

```bash
python password_generator.py --help
```

## Nümunə çıxış

```
K7$mP9@xQ2vL4nR8   🔥 Çox güclü
A3#hJ8&wE5tY1zX6   🔥 Çox güclü
```

## Niyə bu alət?

Çoxu password generator-lar sadə random istifadə edir. Bu alət:

1. Kriptografik cəhətdən təhlükəsizdir (`secrets` modulu)
2. Şifrənin hər növ karakterdən ibarət olmasını təmin edir
3. Oxşar əlifləri aradan qaldıraraq yadda saxlamağı asanlaşdırır

## Lisenziya

MIT License — istədiyin kimi istifadə edə, dəyişdirə və paylaşa bilərsən.

---

⭐ Əgər bəyəndinsə star qoy!  
💬 Təklif və ya bug tapdınsa Issue aç.
