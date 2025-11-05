tiles_data = [{"name": "Start", "type": "start", "city": None},

    # תל אביב - הכי יקרה
    {"name": "אלנבי", "type": "property", "price": 400, "rent": 150, "city": "תל אביב"},
    {"name": "דיזנגוף", "type": "property", "price": 420, "rent": 160, "city": "תל אביב"},
    {"name": "בן יהודה", "type": "property", "price": 440, "rent": 170, "city": "תל אביב"},

    {"name": "Income Tax", "type": "tax", "amount": 50, "city": None},
    {"name": "תחנת רכבת צפון", "type": "property", "price": 200, "rent": 50, "city": None},

    # ירושלים
    {"name": "הכנסת", "type": "property", "price": 360, "rent": 140, "city": "ירושלים"},
    {"name": "רחוב יפו", "type": "property", "price": 380, "rent": 150, "city": "ירושלים"},
    {"name": "קניון מלחה", "type": "property", "price": 400, "rent": 160, "city": "ירושלים"},

    {"name": "Chance", "type": "bonus", "amount": 60, "city": None},
    {"name": "כלא", "type": "jail", "city": None},

    # רמת גן
    {"name": "בורסה", "type": "property", "price": 300, "rent": 120, "city": "רמת גן"},
    {"name": "ז'בוטינסקי", "type": "property", "price": 320, "rent": 130, "city": "רמת גן"},
    {"name": "מגדלי משה אביב", "type": "property", "price": 340, "rent": 140, "city": "רמת גן"},

    {"name": "Tax", "type": "tax", "amount": 40, "city": None},
    {"name": "תחנת רכבת דרום", "type": "property", "price": 200, "rent": 50, "city": None},

    # חיפה
    {"name": "שדרות מוריה", "type": "property", "price": 260, "rent": 100, "city": "חיפה"},
    {"name": "הטכניון", "type": "property", "price": 280, "rent": 110, "city": "חיפה"},
    {"name": "הדר", "type": "property", "price": 300, "rent": 120, "city": "חיפה"},

    {"name": "Bonus", "type": "bonus", "amount": 50, "city": None},
    {"name": "תחנת רכבת מרכזית", "type": "property", "price": 200, "rent": 50, "city": None},

    # אילת
    {"name": "הטיילת", "type": "property", "price": 180, "rent": 60, "city": "אילת"},
    {"name": "ים סוף", "type": "property", "price": 200, "rent": 70, "city": "אילת"},
    {"name": "שדה התעופה", "type": "property", "price": 220, "rent": 80, "city": "אילת"},

    {"name": "Go To Jail", "type": "go_to_jail", "city": None},
    {"name": "Luxury Tax", "type": "tax", "amount": 75, "city": None},
    {"name": "Bonus", "type": "bonus", "amount": 60, "city": None},

    # חיפה 2 (לסיבוב אחרון להשלמת 40)
    {"name": "נמל חיפה", "type": "property", "price": 260, "rent": 100, "city": "חיפה"},
    {"name": "הכרמלית", "type": "property", "price": 280, "rent": 110, "city": "חיפה"},
    {"name": "חוף דדו", "type": "property", "price": 300, "rent": 120, "city": "חיפה"},

    {"name": "תחנת רכבת מזרח", "type": "property", "price": 200, "rent": 50, "city": None},
    {"name": "Bonus", "type": "bonus", "amount": 50, "city": None},
    {"name": "סיום", "type": "end", "city": None}
]
print(len(tiles_data))
