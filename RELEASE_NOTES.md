# FNIRSI HS-02A Ukrainian Firmware — Beta 1.1

**9 грудня 2026 року · V2.1.1_260112 · 9/9 PASS**

Українізація стабільно працює на протестованій заводській прошивці V2.1.1_260112 з повним збереженням перевіреного функціоналу. Нова база замінює проблемну V2.2.4_261105; симптом BUG-001 у Beta 1.1 не відтворюється.

## Що нового
- 46 локалізованих текстових ресурсів: налаштування температури, режим сну, системні параметри, орієнтація дисплея, калібрування, мова, інформація про пристрій, попередження.
- Новий читабельний шрифт Arimo Regular (метрично сумісний з Arial), монохромні таблиці 6×12 та 8×16, по 43 адаптовані літерні слоти; цифри та пунктуація заводські.
- Збережено роботу таймера сну, детектування руху, автоматичного пробудження, збереження налаштувань, температурного контролю, автовимкнення та перевірених захисних функцій.
- Після відключення живлення повторні цикли пройшли перевірку.
- Патч перевіряє SHA-256 точного заводського образу та результату; розмір 71 724 байти, змінено 1 202 байти.

## Готовий архів

[Завантажити FNIRSI HS‑02A UKR Beta 1.1 FULL ZIP](https://github.com/KADIM-1488-AB3/FNIRSI-HS-02A-Ukrainian-Firmware/raw/refs/heads/full-firmware/downloads/FNIRSI_HS02A_UKR_Beta_1.1_FULL.zip) · [Файл у репозиторії](downloads/FNIRSI_HS02A_UKR_Beta_1.1_FULL.zip).

Архів містить локалізований BIN, контрольні суми, актуальну інструкцію та протокол тестування. Патч застосовувати не потрібно. Бінарний образ не змінено.

- SHA‑256 ZIP: `421b1bc7f4b8caa164643ac495de8badbb270539b872c2522410b59b0dbc89db`
- SHA‑256 BIN: `f70a1d760e22109babb22bfc68d46bee0164fa511a6c033105910ca4b9710528`

## Відомі обмеження
Перевірено один фізичний пристрій за звітом автора. Довготривала експлуатація, інші апаратні ревізії та внутрішня контрольна сума Bootloader незалежно не верифіковані. Використано ASCII-слоти, а не повний Unicode; неперекладені латинські рядки можуть відображатися інакше. Це не офіційна прошивка FNIRSI. Збережіть заводський образ, не обходьте перевірки завантажувача, використовуйте інструкції виробника та не залишайте нагрітий паяльник без нагляду. Гілка `main` містить лише патч і документацію, без готового BIN.

## English summary
Ukrainian localization for FNIRSI HS-02A, based on stock V2.1.1_260112. New Arimo Regular raster font and 46 localized text resources. All nine reported hardware regression checks passed, including motion-based wake-up, temperature stability and tested safety functions. BUG-001 no longer reproduces on this build; its exact root cause remains unknown. This branch contains the prebuilt beta archive; other hardware revisions and long-term reliability are not validated.
