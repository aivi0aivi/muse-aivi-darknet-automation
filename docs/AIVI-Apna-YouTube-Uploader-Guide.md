# Apna YouTube Uploader — Setup Guide (Indian Hinglish)

Third party ko channel ka access nahi denge. Ye hamara khud ka uploader hai, YouTube ki official API se chalta hai. Ek baar setup karna hai, phir roz shaam 7:30 ka Short agent khud upload karega.

## Tumhe kya-kya karna hai (ek-ek step)

### Step 1: Google Cloud project banao
1. https://console.cloud.google.com kholo, usi Google account se login karo jisse **Aivi Ethical** channel hai.
2. Upar project wale dropdown par click karo → **New Project** → naam rakho `AIVI Uploader` → Create.

### Step 2: YouTube API on karo
1. Left menu → **APIs & Services** → **Library**.
2. Search mein `YouTube Data API v3` likho → us par click → **Enable**.

### Step 3: Permission screen (OAuth consent) banao
1. Left menu → **APIs & Services** → **OAuth consent screen**.
2. User type: **External** → Create.
3. App name: `AIVI Uploader`, apna email dalo, baaki khaali chhod kar Save karte jao.
4. **Test users** mein apna wahi Google email add karo (jisse channel hai). Ye zaroori hai, warna login nahi hoga.

### Step 4: Credentials download karo
1. Left menu → **APIs & Services** → **Credentials**.
2. **Create Credentials** → **OAuth client ID**.
3. Application type: **Desktop app** → naam `AIVI Uploader` → Create.
4. **Download JSON** dabao. File ka naam badal kar `client_secret.json` rakho.
5. Ye file Muse ko do / `workspace/youtube-uploader/` folder mein rakho. **Ye secret hai — kisi aur ko mat bhejna, public jagah mat dalna.**

### Step 5: Ek baar login permission do
- Agent `upload.py --auth` chalayega, browser khulega.
- Apna Aivi Ethical wala Google account chuno → Allow karo.
- "Google hasn't verified this app" warning aayegi — **Advanced → Go to AIVI Uploader** dabana hai. Ye warning isliye hai kyunki app hamari khud ki hai, Google ne check nahi ki. Apni app hai, darne ki baat nahi.
- Uske baad token save ho jayega, dobara login nahi lagega.

## Ek sachhi baat — private lock wali dikkat

Google ka rule hai: **naye, bina audit wale API project se upload ki gayi video private lock ho sakti hai** — matlab video public nahi hogi jab tak Google project ka audit/verification na kar le. Ye sabke saath hota hai jo apna uploader banata hai.

Raaste:
1. **Audit ke liye apply karo** — YouTube API Services ka audit form bharna hota hai (https://support.google.com/youtube/contact/yt_api_form). Google check karke project ko verified kar deta hai, phir uploads public honge. Isme kuch din lag sakte hain.
2. **Tab tak** — pehle ek test video unlisted/private upload karke dekho kya hota hai. Agar private lock aaya, toh roz ka Short tab tak manual upload chalega, audit approve hote hi agent khud upload shuru kar dega.

## Roz ka kaam kese hoga
- Shaam ~6:30 agent Final Check APPROVED Short ko schedule ke saath upload karega (video private rahega).
- **7:30 baje video khud public ho jayegi** (publishAt schedule).
- Agent tumhe link bhej dega, tum pehle ghante comments ke reply doge.
- Settings pehle se set rahengi: made-for-kids **No**, AI disclosure **Yes**, Hindi, Education category.

## Files kahan hain
- Uploader: `workspace/youtube-uploader/upload.py`
- `client_secret.json` aur `token.json` isi folder mein rahenge, dono secret hain.
- Upload ka record: `workspace/youtube-uploader/uploaded-log.txt`
