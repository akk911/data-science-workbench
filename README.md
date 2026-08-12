# Data Science Workbench | منصة العمل في علم البيانات

> Reusable toolkit for data-science cases: EDA, modeling, and client-ready reporting.
> أداة قابلة لإعادة الاستخدام لحالات علم البيانات: استكشاف البيانات، النمذجة، وتقارير جاهزة للعملاء.

---

## 🇬🇧 English

A starter repo for any data-science engagement. Copy a template, point it at your
data, and go from raw file → cleaned → analyzed → reported.

### Structure
```
data-science-workbench/
├── README.md                 # this file
├── requirements.txt          # python deps
├── .gitignore
├── notebooks/
│   ├── 01_eda_template.ipynb       # reusable EDA workflow
│   └── 02_modeling_template.ipynb  # classification/regression starter
├── src/
│   ├── load.py               # load csv / excel / sql
│   ├── clean.py              # cleaning + imputation helpers
│   ├── visualize.py          # standard chart library
│   └── evaluate.py           # metrics + report helpers
├── templates/
│   └── analysis_report.md    # client-ready report skeleton
└── cases/                    # drop per-project folders here
    └── .gitkeep
```

### Quick start
```bash
python -m venv .venv && source .venv/bin/activate   # windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
# open notebooks/01_eda_template.ipynb
```

### Conventions
- Keep raw data out of git (see .gitignore). Symlink or reference from `cases/`.
- Each case = one folder under `cases/<client>_<project>/`.
- Every analysis ends with a report using `templates/analysis_report.md`.

---

## 🇰🇼 العربية

مستودع انطلاق لأي مهمة في علم البيانات. انسخ القالب، وجّهه لبياناتك،
وانتقل من ملف خام → منظّف → محلَّل → مُتقرَّر.

### البنية
```
data-science-workbench/
├── README.md                 # هذا الملف
├── requirements.txt          # اعتماديات بايثون
├── .gitignore
├── notebooks/                # دفاتر جوبيتر الجاهزة
├── src/                      # وحدات مساعدة (تحميل، تنظيف، رسم، تقييم)
├── templates/                # هيكل التقرير للعميل
└── cases/                    # مجلدات المشاريع لكل عميل
```

### البداية السريعة
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

### اتفاقيات العمل
- لا ترفع البيانات الخام إلى المستودع (انظر .gitignore).
- كل حالة = مجلد واحد داخل cases/.
- كل تحليل ينتهي بتقرير باستخدام templates/analysis_report.md.

---

## License
MIT — use freely for client and personal work.
