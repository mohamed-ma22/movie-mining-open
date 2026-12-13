# Movie Mining

[العربية](#العربية) · [English](#english)

## العربية

تطبيق ويب لتوصيات الأفلام وتحليل الجمهور، هنا في صورة build جاهز: ملفات HTML وJS وCSS مبنية مسبقًا في جذر المشروع، فلا حاجة إلى Node أو `npm install`.

**التشغيل على ويندوز:** دبل كليك على `OPEN_PROJECT.bat`. الواجهة تفتح على <http://localhost:4300>. الخطوات بالتفصيل في `README.txt`.

**التشغيل على لينكس أو ماك:**

```bash
python3 server.py
```

ثم افتح <http://localhost:4300>.

`server.py` سيرفر Python بسيط على المنفذ 4300 يمنع الكاش، ويرجع `index.html` لأي مسار غير موجود حتى يعمل التنقل داخل التطبيق.

**محتوى مجلد `data`:**

- `user-profiles.json`: مفتاحان، `userIds` (6040 مستخدمًا) و`profiles`، ولكل مستخدم قائمة بأرقام الأفلام التي قيّمها.
- `item-neighbors.json`: مفتاحان، `idx` (3883 فيلمًا) و`sim1000`، ولكل فيلم قائمة أفلام مجاورة مرتبة بدرجة التشابه.

هذان الملفان يحتويان على أرقام تعريف الأفلام والتقييمات فقط، ولا يحملان أي بيانات شخصية.

**وصف المشروع حسب صفحة التطبيق نفسها (`index.html`):** توصيات أفلام وتعدين جمهور على بيانات MovieLens 1M، باستخدام content-based و item/user collaborative filtering و K-Means لتجميع الجمهور. الواجهة تدعم العربية والإنجليزية.

**صور الأفيش (اختياري):** يمكن إدخال مفتاح TMDB API من داخل التطبيق لجلب صور الأفيش. المفتاح يُخزَّن في متصفحك فقط (`localStorage`) ولا يوجد أي مفتاح داخل الكود. بدون مفتاح، يستخدم التطبيق صورًا مولّدة.

**ملفات أخرى:** `_redirects` لإعداد استضافة ثابتة تُرجع كل المسارات إلى `index.html`، و`favicon.ico` أيقونة الموقع.

## English

A web app for movie recommendations and audience mining, shipped here as a prebuilt bundle: the HTML, JS and CSS are already built at the repo root, so no Node or `npm install` is needed.

**Run on Windows:** double-click `OPEN_PROJECT.bat`. The app opens at <http://localhost:4300>. `README.txt` has the same steps in Arabic.

**Run on Linux or macOS:**

```bash
python3 server.py
```

Then open <http://localhost:4300>.

`server.py` is a small Python server on port 4300. It disables caching and serves `index.html` for any path that does not exist, so in-app navigation works.

**What `data` holds:**

- `user-profiles.json`: `userIds` (6,040 users) and `profiles`, where each profile is the list of movie ids that user rated.
- `item-neighbors.json`: `idx` (3,883 movies) and `sim1000`, where each movie has a ranked list of neighbouring movies by similarity.

Both files hold film ids and ratings only. No personal data.

**What the app's own page says (`index.html`):** movie recommendations and audience mining on MovieLens 1M, using content-based, item/user collaborative filtering and K-Means audience groups. The interface switches between Arabic and English.

**Posters (optional):** a TMDB API key can be pasted inside the app to load poster images. It is stored in your browser only (`localStorage`), and no key is in the code. Without a key the app uses generated artwork.

**Other files:** `_redirects` sets a static-hosting fallback that returns every path to `index.html`, and `favicon.ico` is the site icon.

## Files

```
index.html, main-*.js, chunk-*.js, styles-*.css, favicon.ico   prebuilt front end
server.py, OPEN_PROJECT.bat                                     local runner (port 4300)
data/user-profiles.json, data/item-neighbors.json               data
_redirects                                                      static hosting fallback
README.txt                                                      run steps (Arabic)
```
