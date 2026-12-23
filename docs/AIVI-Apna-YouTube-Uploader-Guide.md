# Own YouTube Uploader — Setup Guide (Indian Hinglish)

Third party to channel of access not will give. This our itself of uploader is, YouTube of official API from runs is. Once setup must be done, then daily evening 7:30 of Short agent itself upload will do.

## You what-what must be done (one by one step)

### Step 1: Google Cloud project make
1. https://console.cloud.google.com open, that same Google account from login do from which **Aivi Ethical** channel is.
2. Above project dropdown on click do → **New Project** → name keep `AIVI Uploader` → Create.

### Step 2: YouTube API on do
1. Left menu → **APIs & Services** → **Library**.
2. Search in `YouTube Data API v3` write → us on click → **Enable**.

### Step 3: Permission screen (OAuth consent) make
1. Left menu → **APIs & Services** → **OAuth consent screen**.
2. User type: **External** → Create.
3. App name: `AIVI Uploader`, own email dalo, remaining empty leave do Save do go.
4. **Test users** in own that same Google email add do (from which channel is). This is necessary, otherwise login will not happen.

### Step 4: Credentials download do
1. Left menu → **APIs & Services** → **Credentials**.
2. **Create Credentials** → **OAuth client ID**.
3. Application type: **Desktop app** → name `AIVI Uploader` → Create.
4. **Download JSON** press. File of name by changing `client_secret.json` keep.
5. This file Muse to do / `workspace/youtube-uploader/` folder in keep. **This secret is — any and to do not to send, public place do not dalna.**

### Step 5: Once login permission do
- Agent `upload.py --auth` will run, browser will open.
- Own Aivi Ethical Google account choose → Allow do.
- "Google hasn't verified this app" warning will come — **Advanced → Go to AIVI Uploader** to press is. This warning therefore is because app our itself of is, Google check not of. Own app is, darne of thing not.
- Its after token save will be done, again login not will be applied.

## One honest thing — private lock dikkat

Google of rule is: **new, without audit API project from upload was done video private lock it is possible** — meaning video public will not happen until Google project of audit/verification not do le. This sabke with happens is which own uploader makes is.

Raaste:
1. **Audit for apply do** — YouTube API Services of audit form to fill happens is (https://support.google.com/youtube/contact/yt_api_form). Google check by doing project to verified do gives is, then uploads public will be. In this some day lag can.
2. **Until then** — first/before one test video unlisted/private upload by doing see what happens is. If private lock came, then daily Short until then manual upload will work, audit approve happen agent itself upload start do will give.

## Daily work kese will be
- Evening ~6:30 agent Final Check APPROVED Short to schedule with upload will do (video private will stay).
- **7:30 baje video itself public will be done** (publishAt schedule).
- Agent you link bhej will give, you first/before hours comments of reply doge.
- Settings first/before from set rahengi: made-for-kids **No**, AI disclosure **Yes**, Hindi, Education category.

## Files where are
- Uploader: `workspace/youtube-uploader/upload.py`
- `client_secret.json` and `token.json` this same folder in will stay, both secret are.
- Upload of record: `workspace/youtube-uploader/uploaded-log.txt`
