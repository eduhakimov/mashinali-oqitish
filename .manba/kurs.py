# -*- coding: utf-8 -*-
FAN = {
    "nom": "Mashinali o‘qitishga kirish",
    "kod": "MOK2706",
    "yonalish": "60610500 – Kompyuter ijiniringi (Kompyuter injiniringi)",
    "shakl": "kunduzgi",
    "kurs": "4-kurs", "semestr": "8-semestr", "kredit": 6,
    "soat": "180 soat: 30 soat ma’ruza, 42 soat laboratoriya (tajriba), 108 soat mustaqil ta’lim",
    "manba": r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\4-kurs Kunduzgi\Mashinali o'qitishga kirish.pdf",
    "tuzuvchi": "N.Abdurazakov – Andijon davlat universiteti “Kompyuter injiniringi” kafedrasi v.b dotsenti",
    "maqsad": (
        "“Mashinali o‘qitishga kirish” fanining asosiy maqsadi talabalarda mashinali o‘qitishning "
        "fundamental tushunchalari, algoritmlari, matematik asoslari va amaliy qo‘llanilishi bo‘yicha "
        "nazariy bilim hamda amaliy ko‘nikmalarni shakllantirishdan iborat. "
        "Fan davomida talabalar ma’lumotlarni tayyorlash, belgilarni tanlash, o‘qitish va testlash "
        "ma’lumotlarini shakllantirish, regression va classification masalalarini yechish, supervised va "
        "unsupervised learning algoritmlaridan foydalanish, model samaradorligini baholash, overfitting "
        "va underfitting muammolarini bartaraf etish hamda model parametrlarini optimallashtirishni "
        "o‘rganadilar."
    ),
}
AMALIY_TUR = "laboratoriya"
MARUZA = [
    (2, "Mashinali o‘qitishga kirish", ["Sun’iy intellekt, ML va Deep Learning tushunchalari, rivojlanish tarixi va qo‘llanish sohalari"]),
    (2, "Mashinali o‘qitish masalalari va ma’lumotlar", ["Dataset, feature, label, target, training va testing tushunchalari"]),
    (2, "Ma’lumotlarni dastlabki qayta ishlash", ["Data cleaning, missing values, outliers va normalization"]),
    (2, "Feature engineering va feature selection", ["Belgilarni yaratish, tanlash va o‘lchamlarni kamaytirish"]),
    (2, "Supervised learning. Linear Regression", ["Chiziqli regression modeli, loss function va gradient descent"]),
    (2, "Classification va Logistic Regression", ["Binary va multiclass classification tushunchalari"]),
    (2, "k-Nearest Neighbors va Support Vector Machine", ["Klassifikatsiya algoritmlarining ishlash prinsiplari"]),
    (2, "Decision Tree va Random Forest", ["Daraxt modellarining tuzilishi va ensemble learning asoslari"]),
    (2, "Modelni baholash", ["Confusion matrix, accuracy, precision, recall, F1-score, ROC-AUC"]),
    (2, "Overfitting, underfitting va regularization", ["Bias-variance trade-off va modelni umumlashtirish"]),
    (2, "Unsupervised Learning", ["Clustering, K-Means, Hierarchical clustering va DBSCAN"]),
    (2, "Dimensionality Reduction", ["PCA va boshqa o‘lchamlarni kamaytirish usullari"]),
    (2, "Ensemble Learning", ["Bagging, boosting, Random Forest, AdaBoost va Gradient Boosting"]),
    (2, "Model optimization", ["Cross-validation, grid search, random search va hyperparameter tuning"]),
    (2, "Mashinali o‘qitish loyihasini ishlab chiqish", ["ML pipeline, modelni saqlash, interpretatsiya va real tizimga joriy etish"]),
]
AMALIY = [
    (2, "Python muhitini tayyorlash. NumPy, Pandas, Matplotlib va Scikit-learn bilan ishlash"),
    (2, "Datasetlarni yuklash, ko‘rish va statistik tahlil qilish"),
    (2, "Missing values va outlierlarni aniqlash va qayta ishlash"),
    (2, "Categorical ma’lumotlarni encoding qilish. Label Encoding va One-Hot Encoding"),
    (2, "Feature scaling: StandardScaler va MinMaxScaler"),
    (2, "Train-test split va cross-validation bilan ishlash"),
    (2, "Linear Regression: uy narxini bashorat qilish modeli"),
    (2, "Polynomial Regression: nochiziqli bog‘lanishni modellashtirish"),
    (2, "Logistic Regression: binary classification modeli"),
    (2, "k-NN: obyektlarni klassifikatsiyalash"),
    (2, "Decision Tree: classification va regression masalalari"),
    (2, "Random Forest: ensemble modelini yaratish va baholash"),
    (2, "SVM: classification va kernel funksiyalaridan foydalanish"),
    (2, "Classification modelini confusion matrix va classification report yordamida baholash"),
    (2, "Overfittingni aniqlash va regularization yordamida modelni yaxshilash"),
    (2, "K-Means clustering: mijozlarni guruhlarga ajratish"),
    (2, "Hierarchical clustering va dendrogramma qurish"),
    (2, "PCA: yuqori o‘lchamli ma’lumotlarni vizuallashtirish va o‘lchamni kamaytirish"),
    (2, "GridSearchCV yordamida hyperparameter optimization"),
    (2, "Ensemble learning: Gradient Boosting va AdaBoost modellarini taqqoslash"),
    (2, "Yakuniy loyiha: real dataset asosida to‘liq Machine Learning pipeline yaratish"),
]
MUSTAQIL = [
    (4, "Sun’iy intellekt va mashinali o‘qitishning rivojlanish tarixi"),
    (4, "Supervised, unsupervised va reinforcement learningni taqqoslash"),
    (4, "Datasetlarni shakllantirish va ma’lumotlar sifati"),
    (4, "Data cleaning va exploratory data analysis"),
    (4, "Missing data bilan ishlash strategiyalari"),
    (4, "Outlierlarni aniqlash va qayta ishlash usullari"),
    (4, "Feature engineering usullari"),
    (4, "Feature selection algoritmlari"),
    (4, "Normalization va standardization usullarini taqqoslash"),
    (4, "Linear Regression algoritmining matematik asoslari"),
    (4, "Gradient Descent algoritmi va uning variantlari"),
    (4, "Logistic Regression va classification masalalari"),
    (4, "k-NN algoritmi va masofa funksiyalari"),
    (4, "Decision Tree algoritmining ishlash prinsipi"),
    (4, "Random Forest va ensemble learning"),
    (4, "Support Vector Machine va kernel funksiyalari"),
    (4, "Classification modelini baholash metrikalari"),
    (4, "Regression modelini baholash metrikalari"),
    (4, "Overfitting, underfitting va bias-variance trade-off"),
    (4, "Regularization: L1 va L2 regularization"),
    (4, "K-Means clustering va optimal cluster sonini aniqlash"),
    (4, "DBSCAN va Hierarchical clustering"),
    (4, "PCA va dimensionality reduction"),
    (4, "Bagging, Boosting va Stacking algoritmlari"),
    (4, "Cross-validation va hyperparameter optimization"),
    (4, "Machine learning modellarini interpretatsiya qilish"),
    (4, "Mustaqil loyiha: real dataset asosida mashinali o‘qitish tizimini ishlab chiqish"),
]
TN = [
    "Mashinali o‘qitish, sun’iy intellekt va deep learning tushunchalarini izohlay oladi.",
    "Mashinali o‘qitish masalasini regression, classification yoki clustering turiga ajrata oladi.",
    "Ma’lumotlar to‘plamini tahlil qilish, tozalash va modelga tayyorlashni amalga oshira oladi.",
    "Missing values, outliers, categorical variables va numerical features bilan ishlay oladi.",
    "Feature engineering va feature selection usullarini qo‘llay oladi.",
    "Training, validation va test datasetlarini to‘g‘ri shakllantira oladi.",
    "Linear va logistic regression modellarini ishlab chiqib, amaliy masalalarda qo‘llay oladi.",
    "k-NN, Decision Tree, Random Forest va SVM algoritmlaridan foydalana oladi.",
    "Clustering va dimensionality reduction algoritmlarini qo‘llay oladi.",
    "Model samaradorligini tegishli metrikalar yordamida baholay oladi.",
    "Overfitting va underfitting holatlarini aniqlab, regularization va boshqa usullar yordamida modelni yaxshilay oladi.",
    "Hyperparameter optimization va cross-validation usullaridan foydalana oladi.",
]
ADABIYOT = [
    # Asosiy adabiyotlar
    "1. Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow. 3rd Edition. O’Reilly Media, 2022.",
    "2. James, G., Witten, D., Hastie, T., Tibshirani, R., Taylor, J. An Introduction to Statistical Learning: with Applications in Python. Springer, 2023.",
    "3. Introduction to Machine Learning with Python. A Guide for Data Scientists. Andreas C. Müller and Sarah Guido. First Edit. O’REILLY. 2016",
    "4. Machine Learning Mastery With Python. Jason Brownlee. Ebook. Edition V1.4. 2016",
    # Qo‘shimcha adabiyotlar
    "5. Artificial Intelligence with Python. Prateek Joshi. Packt Publishing. 2017",
    "6. Introduction to Mathematical statistics. V. Hogg,W. McKean, T. Craig. Eith Edit. Pearson. 2019",
    "7. Data Structures and Algorithms in Python. T. Goodrich, Roberto Tamassia, H. Goldwasser. Wiley. 2013",
    "8. Data Mining. Jiawei Han, Micheline Kamber, Jian Pei. Third Edition. MK. 2012 Learning Pandas. Free eBook from stackoverlow contributers. 2020 Guide to NumPy. Travis E. Oliphan. 2006.",
    # Axborot manbaalari
    "9. Darslarni tashkil etish yo‘riqnomasi: https://chatgpt.com/share/6ac04495-2334-83ed-befd-141de984aad4",
    "10. https://www.kaggle.com/discussions/general/162130",
    "11. www.machinelearningmastery.com",
    "12. www.geeksforgeeks.org",
    "13. https://realpythin.com",
]
MOSLIK = []  # Bu fan uchun boshqa variant (fayl) topilmadi.
IZOH = (
    "1) Fan ma’lumotlari jadvalida (1-bo‘lim) «Fanning nomi» katagida xato ravishda boshqa fan nomi yozilgan: "
    "«Obyektga yo‘naltirilgan dasturlash tillari». Fan nomi muqovadan va «Fanning maqsadi» matnidan olindi: "
    "«Mashinali o‘qitishga kirish». "
    "2) Jadvalda amaliy mashg‘ulot «-», tajriba 42 soat; mavzular jadvalida «Laboratoriya mashg‘ulotlar (L)» 42 soat — "
    "shuning uchun AMALIY_TUR = laboratoriya. Soatlar mos: 30 + 42 + 108 = 180; M1–M15 (15×2=30), L1–L21 (21×2=42), MT 1–27 (27×4=108). "
    "3) «Fanni o‘zlashtirish uchun zarur boshlang‘ich bilimlar» ro‘yxatining 3-bandida fanning o‘zi ko‘rsatilgan: "
    "«Algoritmlar va ma’lumotlar tuzilmalari/Mashinali o‘qitishga kirish.» (skandagi nomuvofiqlik). "
    "4) Muqovada yo‘nalish nomi «Kompyuter ijiniringi (Kompyuter injiniringi)» deb yozilgan — aynan qoldirildi. "
    "5) Tuzuvchi 2-sahifada «N.Abdurazakov», oxirgi sahifada «N.N.Abdurazakov»; kafedra mudiri I.A.Ovxunov. "
    "6) «Fanning vazifalari» matni (maqsad bo‘limida) FAN['maqsad'] ga kiritilmadi: «Mashinali o‘qitishning asosiy tushunchalari, "
    "rivojlanish tarixi va zamonaviy yo‘nalishlarini o‘rgatish. Sun’iy intellekt, mashinali o‘qitish va chuqur o‘qitish "
    "o‘rtasidagi bog‘liqlikni tushuntirish. Mashinali o‘qitish masalalarini regression, classification va clustering kabi "
    "asosiy turlarga ajratish ko‘nikmasini shakllantirish. Ma’lumotlarni yig‘ish, tozalash, transformatsiya qilish va model "
    "uchun tayyorlash usullarini o‘rgatish. Feature engineering va feature selection usullaridan foydalanish ko‘nikmasini "
    "shakllantirish. Supervised learning algoritmlarining ishlash prinsiplarini o‘rgatish.» "
    "7) Ma’ruzalarda kichik mavzular kursivda emas, qalin sarlavhadan keyingi oddiy matn sifatida berilgan; har birida bitta gap. "
    "8) Adabiyotlar 11–13-bandlar (oxirgi sahifa) skanda xira: nuqta/qo‘sh nuqta belgilari ko‘rinmaydi, URL shaklida tiklandi; "
    "13-band skanda «realpythin» deb o‘qiladi (ehtimol realpython) — o‘zgartirilmadi. Adabiyotlardagi imlo xatolari "
    "(«Eith Edit», «stackoverlow contributers», «Oliphan») aynan qoldirildi. "
    "[o‘qilmadi] belgisi qo‘yilgan joy yo‘q."
)
