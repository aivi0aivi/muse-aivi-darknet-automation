# AIVI Discovery Call + Proposal Kit — 19 Dec 2026

> **Maksad:** Jab koi startup founder reply kare, toh 30-minute call se 24 ghante ke andar saaf proposal bhejne tak ka poora ready system. Ye kit `AIVI-Security-Pentesting-Package.md` (packages, RoE, report structure) aur `AIVI-Pentesting-OnePager-Draft.md` ko repeat nahi karta — unke beech ka gap bharta hai: call par kya poochna hai, package kaise choose karna hai, scope kaise freeze karna hai, proposal mein kya bharna hai.
>
> **Rules (non-negotiable):** Client ko kuch bhejna, ads, paisa, page live — user ke haath mein. Testing sirf written permission + agreed scope mein. Jo confirm nahi, wahan `[CONFIRM]` — naam, pricing final, public contact, experience/certification claim invent nahi karna.

---

## 1) Call se pehle — 10 minute ki taiyaari

Founder ki public jaankari se sirf ye note karo (koi scan/test bilkul nahi):

- [ ] Startup ka naam, product ek line mein, website/app link (public)
- [ ] Signal kyun abhi: launch / funding / enterprise client / app relaunch — jo public source se mila, source note ke saath
- [ ] Founder/CTO ka naam aur role (public profile se)
- [ ] Product type: web / mobile / dono; payment, health ya financial data jaisa sensitive flow dikhta hai kya (public pages se)
- [ ] Ek personalised line call shuru karne ke liye

**Taiyaari mein kabhi nahi:** bina permission koi vulnerability check, login try, ya "mujhe ek bug mila" wala daava. Ye trust todta hai.

---

## 2) 30-minute discovery call — minute-by-minute script

### 0–3 min: Shuruaat aur agenda
> "Thanks time dene ke liye. Main 30 minute mein teen cheezein samajhna chahta hoon — aapka product aur users, security ki zaroorat abhi kyun padi, aur scope kitna bada hai. Uske baad main 24 ghante mein ek saaf 1-page proposal bhej dunga jisme scope, timeline aur price clearly likha hoga. Koi pressure nahi — agar fit nahi laga toh bhi main honestly bata dunga. Theek hai?"

### 3–12 min: Product aur risk samjho (sunna zyada, bolna kam)
1. Product kya karta hai, users kaun hain, abhi kitne active users hain (range chalega)?
2. Web app, mobile app, API — kya-kya live hai? Koi naya launch/relaunch aane wala hai?
3. User roles kitne hain — normal user, admin, vendor, support?
4. Sensitive data kya hai — payment, wallet, health, documents, location?
5. Login kaise hota hai — password, OTP, Google/social, 2FA hai kya?
6. Payment flow hai toh gateway kaun sa hai? (Gateway khud scope se bahar rahega, sirf aapke integration flow ki baat hogi.)

### 12–20 min: Zaroorat aur deadline
7. Security review abhi kyun — enterprise client maang raha hai, investor due diligence, launch se pehle ki check, ya koi incident/scare hua?
8. Koi hard deadline hai kya — client ko report kab tak dikhani hai?
9. Pehle kabhi pentest/security audit hua hai? Report hai toh kya fix ho chuka hai?
10. Staging environment hai ya testing production par hogi? Test accounts mil sakte hain har role ke?
11. Report kaun padhega — sirf aap, dev team, ya investor/enterprise client ko bhi jayegi?

### 20–26 min: Package recommend karo (neeche wale decision tree se)
> "Jo aapne bataya, uske hisaab se [Basic / Standard / Premium] sahi rahega, kyunki [ek line ki wajah — roles/flows/deadline]. Isme [scope ek line], [timeline], report + walkthrough + retest shamil hai. Indicative range [CONFIRM: final pricing user approve karega — package file ki range hi bolo, pakka price proposal mein scope freeze ke baad]. Testing sirf aapki written permission aur agreed scope ke andar hogi."

### 26–30 min: Band karo, agla step pakka karo
> "Main kal tak proposal bhej dunga — scope, out-of-scope, timeline, price, sab likha hoga. Aapko sirf scope confirm karke written authorisation deni hogi, phir hum test accounts aur kickoff date fix karenge. Proposal kis email par bhejun? Aur agar beech mein koi sawal aaye toh yahin message kar dijiyega."

Call ke turant baad neeche wali worksheet bharo — yaad par mat chhodo.

---

## 3) Package choose karne ka decision tree

| Call mein ye suna | Package |
|---|---|
| Sirf 1 app (web ya mobile), 1 role, launch se pehle common galtiyan pakadni hain, budget tight | **Basic — Launch Check** |
| Paying users hain, web + API ya web + mobile, 2–3 roles, enterprise/investor ko report dikhani hai | **Standard — Startup Shield** (default recommendation) |
| Funding/enterprise deal ke liye deep assurance, payment/health/financial data, kai roles, business-logic abuse cases bhi chahiye | **Premium — Investor / Enterprise Ready** |

**Scope chhota karke sasta mat karo.** Budget kam hai toh Basic ko pilot banao, scope saaf chhota rakho. Free testing kabhi offer mat karo.

### Red flags — call par hi politely mana / pause karo
- "Bina bataye kisi aur ki website/app test kar do" → saaf mana. Sirf apne system ya written permission wale scope mein.
- "Guarantee do ki app 100% secure ho jayegi / certificate de do" → samjhao: pentest point-in-time assessment hai, guarantee nahi.
- "Pehle free mein kuch bugs dikhao, phir sochenge" → mana; paid Basic pilot suggest karo.
- Deadline itni tight ki scope freeze + authorisation bina testing shuru karni pade → mana ya date aage badhao. Permission bina shuruaat kabhi nahi.
- Production par destructive testing / DoS ki maang → RoE ke bahar hai; alag written agreement bina nahi.

---

## 4) Call ke baad ki worksheet (copy karke har lead ke liye bharo)

```
Lead worksheet — [Startup naam] — [Call date]
Founder/CTO: [naam, role, email/LinkedIn]
Product: [ek line] | Web: [URL] | Mobile: [Android/iOS, version] | API: [hai/nahi]
Users: [range] | Roles: [list] | Sensitive data: [payment/health/docs/...]
Auth: [password/OTP/social/2FA]
Zaroorat kyun abhi: [enterprise/investor/launch/incident]
Deadline: [date ya "koi hard deadline nahi"]
Pehle pentest hua: [haan/nahi, kab]
Environment: [staging/production] | Test accounts: [milenge? kitne role ke]
Report padhega: [founder/dev team/investor/enterprise]
Recommend kiya package: [Basic/Standard/Premium] — wajah: [ek line]
Indicative range jo bola: [range] | Final price: [CONFIRM — scope freeze ke baad]
Agla step + date: [proposal bhejna / follow-up call]
Notes: [koi khaas baat, sensitive flow, chinta]
```

---

## 5) Proposal template — bhar kar bhejne layak

> Bhejne se pehle user confirm kare: final price (client-facing naam AIVI DARKNET COMMUNITY 20 Dec 2026 ko confirm ho gaya hai), payment terms, public contact. Bina confirm kiye proposal client ko mat bhejo.

---

**AIVI DARKNET COMMUNITY — Web/App Pentesting Proposal**

Client: [Startup ka legal/company naam] · Date: [date] · Proposal validity: [7/14 din]

**1. Samajh:** [Startup] ka [product ek line] hai, jise [users] use karte hain. Aapko [launch safety / enterprise client / investor readiness] ke liye ek saaf security assessment chahiye.

**2. Objective:** Agreed scope mein security kamzoriyan dhoondhna, unka business impact simple language mein samjhana, aur developer-ready fixes ke saath report + retest dena.

**3. Scope (sirf ye test hoga):**
- Web: [exact URLs/domains]
- Mobile: [app naam, package/bundle ID, build version]
- API: [base URLs]
- Roles: [user/admin/...] — har role ke test accounts client dega
- Environment: [staging/production]

**4. Out of scope:** [third-party services, payment gateway khud, dusri companies ke systems, DoS/DDoS, social engineering/phishing — jab tak alag written agreement na ho]

**5. Methodology:** Scope ke andar manual testing (OWASP-focused) + automated support, findings ki manual verification, redacted evidence ke saath reporting. Real user data access/download nahi kiya jayega.

**6. Deliverables:** Executive summary, detailed technical report (severity, impact, evidence, fix), remediation priority list, [30/60/90]-minute walkthrough call, [1/2] retest round agreed window mein.

**7. Timeline:** Kickoff [date, authorisation + test accounts milne ke baad] → Testing [X working days] → Report [date] → Retest window [report ke baad Y din].

**8. Client se chahiye:** Written authorisation (authorised person ka naam/designation/email), test accounts har role ke, staging access/app build, ek technical point-of-contact, emergency contact.

**9. Pricing:** [Package naam] — ₹[CONFIRM: final price] + taxes applicable hon toh alag. Payment: [CONFIRM: e.g. 50% advance scope freeze par, 50% report delivery par].

**10. Rules of Engagement (summary):** Testing sirf upar wale scope aur agreed time window mein hogi. Critical finding mile toh report ka wait kiye bina turant inform kiya jayega. Service impact dikhe toh testing rok kar inform kiya jayega. Report sirf aapke authorised logon ko jayegi; aapki permission bina case study/logo/testimonial use nahi hoga.

**11. Confidentiality:** [NDA / confidentiality clause — CONFIRM]

**12. Acceptance:** Is proposal ko email par confirm / sign karke aap scope aur testing authorisation confirm karte hain. Uske baad hi testing shuru hogi.

Contact: [CONFIRM: public email/WhatsApp] · AIVI DARKNET COMMUNITY

---

## 6) Proposal ke baad follow-up (drafts — bhejna user ke haath mein)

**Day 2 — value-add note:**
> Hi [Name], proposal par koi sawal ho toh main yahin hoon. Ek chhoti si tip: test accounts aur staging access pehle se ready rakhne se testing window chhota ho jata hai, report jaldi milti hai.

**Day 5 — short reminder:**
> Hi [Name], bas check kar raha tha — [package] proposal par aage badhein ya scope mein kuch badalna hai? Deadline [date] ko dhyan mein rakh kar pooch raha hoon.

**Day 10 — polite close:**
> Hi [Name], lagta hai abhi timing sahi nahi hai — koi baat nahi. Proposal [validity date] tak valid hai; jab security review ka time aaye, bas ek message kar dijiyega, scope wahin se aage badha lenge.

Har follow-up ka record worksheet mein rakho: date, reply, agla step. Ek hi message baar-baar copy-paste mat karo; har baar ek nayi, kaam ki line jodo.

---

## 7) Internal checklist — proposal bhejne se pehle

- [ ] Worksheet poori bhari hai, kuch assumed nahi hai
- [ ] Scope mein har URL/app/API/role exact likha hai; out-of-scope saaf hai
- [ ] Package decision tree se match karta hai; price scope se match karta hai
- [ ] `[CONFIRM]` wale hisse user ne confirm kiye hain (final price, payment terms, contact; naam AIVI DARKNET COMMUNITY confirm hai)
- [ ] Koi fake claim nahi — experience, clients, reviews, "100% secure" kuch nahi
- [ ] Authorisation section hai; testing permission ke baad hi shuru hogi, ye likha hai
- [ ] Bhejna user khud karega — agent client ko kuch nahi bhejega

## Agla kadam (is kit ke baad)
1. User confirm kare (ek-ek karke): pehle 3 clients ki launch pricing, public contact. (Client-facing naam AIVI DARKNET COMMUNITY 20 Dec 2026 ko confirm ho gaya.)
2. Dummy app par sample report — proposal ke saath dikhane ke liye (package file ka pending next step).
3. Pehli outreach list — public jaankari, sources ke saath; bhejna user ke haath mein.
