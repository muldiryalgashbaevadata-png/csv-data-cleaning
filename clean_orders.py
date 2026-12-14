import io
import pandas as pd

raw_data = """Order_ID|Customer_Name|Email|Phone|Order_Date|Total|City
ORD-501|  john   smith |JOHN.SMITH@GMAIL.COM|(212) 555-0148|05/12/2026|$1,250.00|New York
ORD-502|Emily Johnson|emily.j@yahoo.com|212.555.0192|2026-05-13|$840.50|Los Angeles
ORD-501|  john   smith |JOHN.SMITH@GMAIL.COM|(212) 555-0148|05/12/2026|$1,250.00|New York
ORD-503|michael  brown||555-0173|May 14, 2026|error|Chicago
ORD-504|SARAH DAVIS|sarah.davis@outlook.com|+1 (305) 555-0129|15.05.2026|$320|Miami"""

# 1. '|' ajratuvchisi bilan o'qish
df = pd.read_csv(io.StringIO(raw_data), sep="|")

# 2. Dublikatlarni o'chirish
df = df.drop_duplicates()

# 3. Ismlarni tartiblash (ortiqcha bo'shliqlarni olib tashlab, bosh harf bilan yozish)
df["Customer_Name"] = (
    df["Customer_Name"]
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)
    .str.title()
)

# 4. Emailni kichik harf qilish va bo'sh joylarni to'ldirish
df["Email"] = (
    df["Email"]
    .fillna("")
    .str.strip()
    .str.lower()
    .replace("", "no_email@provided.com")
)

# 5. Sanalarni yagona (YYYY-MM-DD) formatga o'tkazish
df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="mixed").dt.strftime(
    "%Y-%m-%d"
)

# 6. Summalarni sof raqamga (float) keltirish
df["Total"] = df["Total"].astype(str).str.replace(r"[$,]", "", regex=True)
df["Total"] = pd.to_numeric(df["Total"], errors="coerce").fillna(0.0)

# 7. Toza CSV sifatida saqlash
df.to_csv("cleaned_us_orders.csv", index=False, encoding="utf-8-sig")
print(df)
