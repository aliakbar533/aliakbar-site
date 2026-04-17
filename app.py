from flask import Flask, render_template, send_file, request, redirect, url_for, session
import qrcode, io, os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "cyber_ali_2025_secure"

PAGE_URL = "https://aliakbar533.pythonanywhere.com"
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "static", "uploads")
ALLOWED = {"png", "jpg", "jpeg", "webp"}
ADMIN_PASSWORD = "Ali@Cyber2025!"  # غيّرها متى شئت

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

PROFILE = {
    "name": "علي أكبر",
    "title": "متخصص أمن سيبراني | مطور مواقع",
    "bio": "أعمل في مجال الأمن السيبراني وحماية الأنظمة والشبكات، وأقدم خدمات تصميم وتطوير المواقع الاحترافية. شغفي هو حماية الفضاء الرقمي وبناء تجارب رقمية متميزة.",
    "skills": ["🔐 اختبار الاختراق", "🛡️ حماية الشبكات", "🌐 تطوير المواقع", "🔍 تحليل الثغرات", "⚙️ Python & Flask"],
    "links": [
        {"platform": "instagram", "label": "انستقرام — الشخصي",  "url": "https://www.instagram.com/aliakbaaaarrrr", "color": "#e1306c", "svg": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>'},
        {"platform": "instagram", "label": "انستقرام — الثاني",  "url": "https://www.instagram.com/__eelliiaa_",   "color": "#c13584", "svg": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>'},
        {"platform": "telegram",  "label": "تيليجرام",            "url": "https://t.me/LILO023",                    "color": "#0088cc", "svg": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.373 0 0 5.373 0 12s5.373 12 12 12 12-5.373 12-12S18.627 0 12 0zm5.562 8.248-1.97 9.289c-.145.658-.537.818-1.084.508l-3-2.21-1.447 1.394c-.16.16-.295.295-.605.295l.213-3.053 5.56-5.023c.242-.213-.054-.333-.373-.12L7.088 14.41l-2.95-.924c-.64-.203-.654-.64.136-.953l11.527-4.448c.537-.194 1.006.131.761.163z"/></svg>'},
        {"platform": "whatsapp",  "label": "واتساب",              "url": "https://wa.me/9647763974362",             "color": "#25d366", "svg": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'},
    ]
}

def get_photo():
    for ext in ["jpg", "jpeg", "png", "webp"]:
        p = os.path.join(UPLOAD_FOLDER, f"profile.{ext}")
        if os.path.exists(p):
            return f"/static/uploads/profile.{ext}"
    return None

@app.route("/")
def index():
    return render_template("index.html", profile=PROFILE, photo=get_photo())

@app.route("/qr")
def qr_image():
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=12, border=3)
    qr.add_data(PAGE_URL)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#0f3460", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png", download_name="qr_aliakbar.png", as_attachment=True)

@app.route("/qr-view")
def qr_view():
    return render_template("qr_page.html", page_url=PAGE_URL, profile=PROFILE)

@app.route("/admin", methods=["GET", "POST"])
def admin():
    msg = ""
    if request.method == "POST":
        action = request.form.get("action")
        if action == "login":
            if request.form.get("password") == ADMIN_PASSWORD:
                session["admin"] = True
            else:
                msg = "كلمة المرور خاطئة"
        elif action == "upload" and session.get("admin"):
            f = request.files.get("photo")
            if f and f.filename:
                ext = f.filename.rsplit(".", 1)[-1].lower()
                if ext in ALLOWED:
                    # حذف الصور القديمة
                    for old_ext in ALLOWED:
                        old = os.path.join(UPLOAD_FOLDER, f"profile.{old_ext}")
                        if os.path.exists(old):
                            os.remove(old)
                    f.save(os.path.join(UPLOAD_FOLDER, f"profile.{ext}"))
                    msg = "✅ تم رفع الصورة بنجاح!"
                else:
                    msg = "❌ صيغة غير مدعومة"
        elif action == "logout":
            session.pop("admin", None)
            return redirect("/admin")
    return render_template("admin.html", admin=session.get("admin"), msg=msg, photo=get_photo())

if __name__ == "__main__":
    app.run(debug=True)
