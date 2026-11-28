# QA jurnali — mashinali-oqitish

**Sana:** 2026-11-28. **Kim:** Claude (QA sessiyasi), subagentlar yordamida.

## Usul
- Har bir dars (o‘zbekcha) headless Chrome’da ochildi: konsol xatolari, barcha vidjet/test yechim bilan sinaldi (`sinov_brauzer.py`) — **0 xato**.
- 375px va 1366px kenglikda gorizontal toshish, singan rasm, profil sayt havolasi tekshirildi.
- Statik tekshiruv: reja.py bandlari ↔ h2 (hammasi mos), emoji, tashqi havolalar (`target=_blank`), rasmlar, Mustaqil ish.
- Mazmun: subagentlar har darsni faktik/test/imlo/syllabus bo‘yicha o‘qib chiqdi; har bir topilma manbada tekshirilib, keyin tuzatildi.
- Python yechimlari `tekshir.py` bilan qayta sinaldi.

## Umumiy tuzatishlar
- `tema.css`: tor ekran uchun «QA-mobil» bloki (select/pre/svg/code, vidjet jadvallari, tab qatorlari, grid min-width).
- Dvigatel CSS (pager, checklist, topbar, code) — dvigatel egasi tuzatdi.

## Manbadagi tuzatishlar (darslar/*.html)
- **m01**: «keyinroq 2030-yilgacha mo‘ljallangan rivojlantirish strategiyasi tasdiqlangan.» → «keyinroq 2030-yilgacha mo‘ljallangan rivojlantirish strategiyasi tasdiqlangan (2026-yil holatiga ko‘ra amalda).»
- **m01**: «Chapda qoidani biz «taxmin» qilamiz, o‘ngda esa» → «Birinchi qismda qoidani biz «taxmin» qilamiz, ikkinchi qismda esa»
- **m03**: «talabaga «200 yoshli» deb qaradi?» → «talabaga «2005 yoshli» deb qaradi?»
- **m04**: «"nom":"Mustaqillik kuni"» → «"nom":"1-sentabr (seshanba; bayram jadvali hisobga olinmaydi)"»
- **m05**: «o‘rtachaga nisbatan qancha yaxshi ekanini 0–1 shkalada ko‘rsatadi.» → «o‘rtachani aytishga nisbatan qancha yaxshi ekanini ko‘rsatadi: 1 — mukammal, 0 — o‘rtacha darajasida (test ma’lumotida m»
- **m06**: «deydigan ahmoq model» → «deydigan sodda model»
- **m08**: «-1 — barcha yadrolar» → «None (1 yadro); -1 — barcha yadrolar»
- **m11**: «yoki Manhattan » → «yoki Manxetten »
- **m13**: «Sayoz daraxt (3–8 barg chuqurligi)» → «Sayoz daraxt (chuqurligi 3–8)»
- **m14**: «(Optuna, scikit-optimize kutubxonalari)» → «(Optuna, Hyperopt kabi kutubxonalar)»
- **m14**: «HalvingGridSearchCV, hozircha eksperimental)» → «HalvingGridSearchCV, 2026-yil holatiga ko‘ra eksperimental)»
- **a08**: «(MUSTAQIL ish mavzusi bilan bog‘liq)» → «(mustaqil ish mavzusi bilan bog‘liq)»
- **a12**: «fetch’siz: o‘zingiz tuzgan» → «Internetdan yuklamasdan: o‘zingiz tuzgan»
- **a13**: «To‘rt bosqich: (1) chiziqli SVM» → «Besh bosqich: (1) chiziqli SVM»
- **a16**: «Klaster markazlarini qanday qilib biznes tiliga o‘giriladi?» → «Klaster markazlari qanday qilib biznes tiliga o‘giriladi?»
- **a16**: «Uzum Market yoki Korzinka kabi kompaniyalar millionlab mijozga alohida taklif yoza olmaydi» → «Yirik chakana savdo va onlayn do‘konlar millionlab mijozga alohida taklif yoza olmaydi — ular odatda mijozlarni»
- **a17**: «tunggi navbatchilik» → «tungi navbatchilik»
- **a20**: «Yangi versiyalarda (1.6+) bu parametr o‘zi eskirgan — kompyuteringizda ogohlantirish chiqs» → «Yangi versiyalarda (1.6+) bu parametr eskirgan deb belgilangan, eng so‘nggi versiyalarda esa butunlay olib tashlangan — »
- **a20**: «yakka daraxtni (76%) ham, Random Forest’ni ham ortda qoldirishini» → «yakka daraxtni (76%) ortda qoldirishini va Random Forest bilan raqobatlasha olishini»
- **a20**: «Kaggle musobaqalarida jadvalli ma’lumotlar bo‘yicha eng ko‘p g‘olib bo‘lgan usullar» → «So‘nggi yillarda (2026-yil holatiga ko‘ra) Kaggle musobaqalarida jadvalli ma’lumotlar bo‘yicha eng ko‘p g‘olib bo‘lgan u»

## Ataylab o‘zgartirilmaganlar
- Tayanch iboralardagi ruscha/inglizcha muqobillar (masalan «Rus tilida: …») — MUALLIF_QOLLANMA qoidasi bo‘yicha (atama muqobili qavsda) ataylab.
- O‘zbekcha birliklar (Gs, MGs, GGs) — o‘zbek ilmiy yozuvida to‘g‘ri.
- Kod ichidagi izoh/print matnlaridagi ASCII apostroflar — testlar buzilmasligi uchun tegilmadi.
- `data-sub="Lugʻat"` (U+02BB) — dvigatel/shablon darajasida, dvigatel egasiga yuborildi.
