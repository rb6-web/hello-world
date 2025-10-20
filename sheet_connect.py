import gspread
from google.oauth2.service_account import Credentials

# نطاق الوصول المطلوب
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

# تحميل بيانات المفتاح (ملف JSON)
creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)

# الاتصال بـ Google Sheets
client = gspread.authorize(creds)

# افتح جدول البيانات باسمك أو برابطه
sheet = client.open("اسم_الجدول").sheet1

# مثال: كتابة بيانات
sheet.append_row(["Hello", "from", "GitHub!"])

print("✅ تم إرسال البيانات إلى Google Sheet بنجاح!")
