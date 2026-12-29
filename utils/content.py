"""Curated defensive cybersecurity awareness content for CyberSafe."""

from __future__ import annotations

from typing import Any, Dict, List

CYBER_THREATS: List[Dict[str, Any]] = [
    {
        "id": "phishing",
        "title": "Phishing",
        "summary": "Deceptive emails, SMS messages, or calls pretending to be trusted organizations to trick people into sharing passwords, OTPs, or payment details.",
        "explanation": (
            "Phishing attacks rely on impersonation and urgency. Attackers copy the tone, logo, or layout of a bank, "
            "college portal, courier service, or workplace tool and ask the victim to click a look-alike link or open a malicious attachment."
        ),
        "warning_signs": [
            "Urgent deadlines such as 'Account suspended in 2 hours' or 'Verify immediately'.",
            "Sender email address or phone number does not match the official domain.",
            "Spelling errors, awkward phrasing, or generic greetings like 'Dear Customer'.",
            "Links that display a slightly altered domain name (for example, 'paypa1-help.example').",
            "Unexpected requests for passwords, PINs, OTPs, or card numbers.",
        ],
        "risks": [
            "Unauthorized takeover of email, banking, or social media accounts.",
            "Direct financial loss through stolen payment credentials.",
            "Attackers using your compromised account to send phishing links to contacts.",
        ],
        "prevention": [
            "Navigate directly to official websites or apps instead of clicking message links.",
            "Always inspect the full sender address and preview link destinations carefully.",
            "Enable Two-Factor Authentication (2FA) using an authenticator app.",
            "Pause and verify unexpected requests using an independent, official phone number.",
        ],
    },
    {
        "id": "malware",
        "title": "Malware",
        "summary": "Malicious software—including viruses, trojans, spyware, and adware—designed to disrupt, damage, or steal data from a device.",
        "explanation": (
            "Malware often arrives disguised as a cracked game, pirated software installer, suspicious browser extension, "
            "or email attachment. Once run, spyware can silently record keystrokes, steal browser sessions, or open remote access."
        ),
        "warning_signs": [
            "Sudden unexplained slowdown, overheating, or rapid battery drain.",
            "New browser toolbars, unfamiliar apps, or redirected homepages you never installed.",
            "Frequent pop-up ads or security alerts urging you to download a 'cleaner' tool.",
            "Antivirus or system firewall mysteriously turning off on its own.",
        ],
        "risks": [
            "Theft of saved passwords, documents, photos, and banking sessions.",
            "Loss of personal files or complete operating system instability.",
            "Device being silently enrolled into a botnet to attack other networks.",
        ],
        "prevention": [
            "Install apps exclusively from official app stores and verified vendor websites.",
            "Keep your operating system, browsers, and built-in security tools updated.",
            "Avoid pirated software, cracked APKs, and unknown email attachments.",
            "Review app permissions and remove unused extensions regularly.",
        ],
    },
    {
        "id": "ransomware",
        "title": "Ransomware",
        "summary": "A severe form of malware that encrypts files or locks entire devices and demands payment in exchange for a decryption key.",
        "explanation": (
            "Ransomware commonly enters devices through phishing attachments, unpatched software flaws, or infected downloads. "
            "After encrypting files, attackers leave a ransom note threatening permanent deletion or public leak of stolen data."
        ),
        "warning_signs": [
            "Documents and photos suddenly fail to open or show unfamiliar file extensions.",
            "A desktop wallpaper change or text file displaying a payment demand.",
            "Rapid unexplained disk activity and disappearing backup files.",
        ],
        "risks": [
            "Temporary or permanent loss of college projects, business records, and personal memories.",
            "Paying the ransom does not guarantee files will be restored.",
            "Severe downtime and potential exposure of private files.",
        ],
        "prevention": [
            "Follow the 3-2-1 backup rule: keep 3 copies on 2 media types with 1 copy offline or in secure cloud storage.",
            "Apply operating system and software security patches promptly.",
            "Never enable macros on untrusted Office documents.",
            "If affected, disconnect the device from Wi-Fi/network immediately and seek trusted IT help.",
        ],
    },
    {
        "id": "identity-theft",
        "title": "Identity Theft",
        "summary": "Unauthorized collection and misuse of personal information such as government IDs, phone numbers, dates of birth, or financial details.",
        "explanation": (
            "Criminals combine leaked data from breaches, overshared social media posts, and phishing forms to impersonate "
            "victims—opening fraudulent credit lines, issuing duplicate SIM cards, or filing false claims in someone else's name."
        ),
        "warning_signs": [
            "Unexpected OTPs, password-reset notices, or account alerts you did not trigger.",
            "Unfamiliar bank charges, loan inquiries, or credit report entries.",
            "Sudden loss of mobile signal caused by an unauthorized SIM swap.",
            "Bills or letters for services you never signed up for.",
        ],
        "risks": [
            "Financial fraud and long-term damage to credit standing.",
            "Stressful and time-consuming legal and account recovery steps.",
            "Impersonation affecting reputation, education, or employment.",
        ],
        "prevention": [
            "Share identity documents only with verified organizations and mask sensitive numbers where allowed.",
            "Avoid posting photos of boarding passes, ID cards, or tickets on public social media.",
            "Set a strong SIM PIN and notify your mobile carrier if service drops unexpectedly.",
            "Monitor bank statements and account login notifications regularly.",
        ],
    },
    {
        "id": "social-engineering",
        "title": "Social Engineering",
        "summary": "Psychological manipulation tactics that persuade people to bypass security practices or reveal confidential information voluntarily.",
        "explanation": (
            "Instead of hacking computers directly, social engineers target human trust, fear, curiosity, or helpfulness. "
            "Examples include pretexting (inventing a believable scenario), baiting (free downloads or USB drives), and urgent authority impersonation."
        ),
        "warning_signs": [
            "High pressure to act immediately before you have time to think or ask someone.",
            "Claims of secrecy—telling you 'Do not discuss this call with anyone'.",
            "Overly emotional triggers such as fear of arrest, medical crisis, or a windfall prize.",
            "Unusual requests that violate normal procedures (like paying via gift cards or UPI).",
        ],
        "risks": [
            "Voluntary disclosure of passwords, OTPs, or sensitive organizational files.",
            "Unauthorized wire transfers or payment approvals.",
            "Physical or remote access granted to untrusted individuals.",
        ],
        "prevention": [
            "Slow down whenever a request triggers urgency, panic, or excitement.",
            "Independently verify callers by hanging up and dialing the official published number.",
            "Remember: legitimate banks, police, and tech support never ask for passwords or OTPs.",
            "Follow a simple rule—trust, but verify through a second channel.",
        ],
    },
    {
        "id": "online-scams",
        "title": "Online Scams",
        "summary": "Fraudulent digital schemes promising fake rewards, jobs, discounts, investments, or urgent assistance to steal money.",
        "explanation": (
            "Online scammers advertise on social media, messaging apps, search ads, and fake storefronts. They often build "
            "trust over several friendly messages before asking for a 'small registration fee', advance deposit, or payment verification."
        ),
        "warning_signs": [
            "Offers that sound too good to be true, such as huge returns with zero risk.",
            "Requests for upfront fees before delivering a job, prize, or refund.",
            "Pressure to move conversations off official platforms to private chat apps.",
            "Poor website transparency: missing physical address, return policy, or genuine reviews.",
        ],
        "risks": [
            "Loss of savings or upfront processing payments.",
            "Harvesting of personal IDs and bank details for follow-up fraud.",
            "Emotional distress and hesitation to seek help.",
        ],
        "prevention": [
            "Research unfamiliar companies, domains, and reviews independently.",
            "Never pay money to receive a prize, lottery payout, or refund.",
            "Use protected payment methods and avoid unverified QR codes or collect requests.",
            "Discuss large or unexpected offers with a trusted friend or family member first.",
        ],
    },
    {
        "id": "data-breaches",
        "title": "Data Breaches",
        "summary": "Security incidents where confidential records stored by a website or service are exposed, copied, or stolen by unauthorized parties.",
        "explanation": (
            "Even cautious users can be affected when a service they use suffers a breach. Exposed emails and reused passwords "
            "are then fed into automated 'credential stuffing' attacks against banking, shopping, and email accounts."
        ),
        "warning_signs": [
            "Official breach notification emails from a service provider you use.",
            "Increase in targeted spam referencing your name, phone number, or past orders.",
            "Unrecognized login attempts reported on other accounts that shared the same password.",
        ],
        "risks": [
            "Cascade account takeovers whenever passwords are reused across websites.",
            "Exposure of personal addresses, phone numbers, and transaction histories.",
            "Higher precision spear-phishing messages targeting you personally.",
        ],
        "prevention": [
            "Use a unique password for every important account—never reuse passwords.",
            "Enable 2FA everywhere it is supported so leaked passwords alone are useless.",
            "Delete unused old accounts to reduce the amount of personal data stored online.",
            "Change passwords promptly whenever a service announces a security incident.",
        ],
    },
    {
        "id": "password-attacks",
        "title": "Password Attacks",
        "summary": "Automated or targeted attempts to guess, crack, or replay user passwords using brute force, dictionaries, or leaked lists.",
        "explanation": (
            "Attackers use high-speed scripts to test millions of common passwords, personal trivia (birthdays, pet names), "
            "and previously leaked email-password combinations. Short or predictable passwords can be guessed in seconds."
        ),
        "warning_signs": [
            "Repeated failed login alerts or account lockout notifications.",
            "Unexpected two-factor approval prompts ('MFA fatigue' attacks).",
            "Notices of sign-in attempts from unfamiliar countries or devices.",
        ],
        "risks": [
            "Full account compromise if a weak or reused password matches.",
            "Access to stored payment cards, private files, and recovery email settings.",
        ],
        "prevention": [
            "Choose long passphrases (12–16+ random characters or 4 unrelated words).",
            "Never use names, birth years, sequential digits ('123456'), or dictionary words alone.",
            "Store unique credentials securely in a reputable password manager.",
            "Never approve unexpected 2FA login prompts—deny them and change your password.",
        ],
    },
]

SAFETY_TIPS: List[Dict[str, Any]] = [
    {
        "id": "strong-passwords",
        "category": "Strong Passwords",
        "summary": "Build unique, hard-to-guess credentials for every account.",
        "tips": [
            "Use at least 12 characters—longer passphrases beat short complex strings.",
            "Combine unrelated words, numbers, and symbols that are memorable to you only.",
            "Never reuse your email or banking password on forums, shopping sites, or games.",
            "Consider using a trusted password manager so you only remember one master passphrase.",
            "Avoid personal details such as your birthday, college name, or phone digits.",
        ],
    },
    {
        "id": "two-factor-auth",
        "category": "Two-Factor Authentication",
        "summary": "Add a second proof of identity so a stolen password alone cannot log in.",
        "tips": [
            "Turn on 2FA for email first—your email resets nearly every other account.",
            "Prefer authenticator apps or hardware security keys over SMS OTPs when available.",
            "Store single-use backup recovery codes offline in a safe place.",
            "If you receive a login prompt you did not start, tap Deny and rotate your password.",
        ],
    },
    {
        "id": "safe-browsing",
        "category": "Safe Browsing",
        "summary": "Verify sites before downloading files or entering information.",
        "tips": [
            "Check the full domain spelling carefully—watch for extra hyphens or swapped letters.",
            "Confirm HTTPS padlock presence before submitting forms (note: HTTPS encrypts transit but does not prove a site is trustworthy).",
            "Keep your browser updated to receive critical security patches automatically.",
            "Block suspicious pop-ups and avoid downloading executables from unfamiliar mirror sites.",
        ],
    },
    {
        "id": "email-security",
        "category": "Email Security",
        "summary": "Filter out deceptive messages before they compromise your accounts.",
        "tips": [
            "Verify the actual sender email address behind the display name.",
            "Hover over links (or long-press on mobile) to preview the destination URL before clicking.",
            "Never open unexpected ZIP, EXE, or macro-enabled document attachments.",
            "Use a separate secondary email for newsletters and low-trust sign-ups.",
        ],
    },
    {
        "id": "social-media-privacy",
        "category": "Social Media Privacy",
        "summary": "Control who can view your personal details, posts, and contacts.",
        "tips": [
            "Set personal profiles to private and review your followers/friends list periodically.",
            "Disable public display of your phone number, birthday, and live location.",
            "Never post photos of ID cards, boarding passes, debit cards, or QR codes publicly.",
            "Review third-party apps connected to your social accounts and revoke unused access.",
        ],
    },
    {
        "id": "public-wifi-safety",
        "category": "Public Wi-Fi Safety",
        "summary": "Stay cautious when connecting in cafes, airports, hostels, or libraries.",
        "tips": [
            "Avoid online banking or sensitive logins on open, unencrypted public Wi-Fi.",
            "Confirm the exact official network name with staff to avoid 'evil twin' rogue hotspots.",
            "Disable automatic Wi-Fi connection and file sharing/AirDrop in public places.",
            "Switch to mobile data or use a reputable VPN when handling confidential work.",
        ],
    },
    {
        "id": "safe-online-payments",
        "category": "Safe Online Payments",
        "summary": "Protect UPI, debit/credit cards, and digital wallets during transactions.",
        "tips": [
            "Remember: you NEVER need to enter a UPI PIN or scan a QR code to receive money.",
            "Set daily transaction limits on cards and enable instant SMS/app transaction alerts.",
            "Never save full card details on unfamiliar shopping websites.",
            "Pay only through official, well-known apps and double-check the recipient name before confirming.",
        ],
    },
    {
        "id": "software-updates",
        "category": "Software Updates",
        "summary": "Close known security holes before attackers can exploit them.",
        "tips": [
            "Enable automatic security updates on Windows, macOS, Android, iOS, and Linux.",
            "Update web browsers, PDF readers, and messaging apps as soon as updates appear.",
            "Restart devices periodically so pending kernel and security patches finish installing.",
            "Stop using outdated operating systems that no longer receive security fixes.",
        ],
    },
    {
        "id": "mobile-security",
        "category": "Mobile Security",
        "summary": "Secure the device that holds your banking apps, OTPs, and identity.",
        "tips": [
            "Protect your lock screen with a strong PIN, password, or biometric unlock.",
            "Only install apps from official stores (Google Play / Apple App Store) and verify developer names.",
            "Deny unnecessary permissions—a calculator app never needs contacts or SMS access.",
            "Enable 'Find My Device' remote locate and wipe features in case of loss or theft.",
        ],
    },
]

SCAM_AWARENESS: List[Dict[str, Any]] = [
    {
        "id": "fake-jobs",
        "title": "Fake Job Offers",
        "how_it_works": (
            "Scammers promise high-paying work-from-home or simple 'like/review' tasks via SMS, email, or messaging apps. "
            "After building trust, they demand registration, training, laptop deposit, or 'task unlock' fees."
        ),
        "warning_signs": [
            "Job offer arrives without any formal interview or application.",
            "Pay is unrealistically high for minimal hours or unskilled tasks.",
            "Recruiter communicates only through free webmail or chat apps.",
            "Request to pay an upfront security deposit, verification fee, or equipment charge.",
        ],
        "prevention": [
            "Legitimate employers never ask candidates to pay money to get hired.",
            "Verify open roles directly on the company's official careers page.",
            "Never share bank credentials or sign blank documents during onboarding.",
        ],
    },
    {
        "id": "upi-scams",
        "title": "UPI Payment Scams",
        "how_it_works": (
            "Fraudsters posing as buyers on marketplace sites send a UPI 'Collect Request' or QR code claiming you must "
            "scan it and enter your PIN to 'receive' payment. Entering your PIN actually sends money OUT of your account."
        ),
        "warning_signs": [
            "Buyer rushes to pay via a QR code or WhatsApp link instead of normal bank/UPI transfer.",
            "Screen displays 'Pay', 'Approve Collect Request', or asks for your UPI PIN.",
            "Caller instructs you to install a screen-sharing app to 'fix a failed payment'.",
        ],
        "prevention": [
            "Golden rule: UPI PIN is ONLY needed to send money—never to receive it.",
            "Decline unexpected collect requests immediately and verify credits inside your own bank app.",
            "Never share your screen while opening banking or UPI applications.",
        ],
    },
    {
        "id": "otp-scams",
        "title": "OTP Scams",
        "how_it_works": (
            "Attackers initiate a password reset, bank transfer, or courier confirmation in your name, then call or message "
            "pretending to be support staff or a friend who 'accidentally sent a code' to your phone."
        ),
        "warning_signs": [
            "Caller claims your SIM, bank account, or parcel will be blocked unless you read back a code.",
            "Unexpected OTP arrives right after a stranger contacts you.",
            "SMS explicitly warns 'Do not share this OTP with anyone', yet the caller asks for it.",
        ],
        "prevention": [
            "Never read, forward, or screenshot an OTP for any caller, friend, or support agent.",
            "End the call calmly if pressured and check your account status directly.",
            "Report suspicious numbers via official telecom or cybercrime channels in your region.",
        ],
    },
    {
        "id": "fake-customer-care",
        "title": "Fake Customer Care Scams",
        "how_it_works": (
            "Scammers plant fake helpline phone numbers in search ads, social comments, and map listings. When victims call "
            "for refunds or delivery issues, fraudsters direct them to phishing forms or remote-access apps."
        ),
        "warning_signs": [
            "Phone number was copied from a random comment, pop-up, or social media post.",
            "Agent asks you to download AnyDesk, TeamViewer, or similar remote-control software.",
            "Agent requests a small 'test transfer' (e.g., 1 or 10 units) to activate a refund.",
        ],
        "prevention": [
            "Always obtain support numbers strictly from inside the official mobile app or verified website.",
            "Never grant remote screen control to an unsolicited or search-discovered support number.",
            "No legitimate refund requires you to enter your card PIN or OTP.",
        ],
    },
    {
        "id": "lottery-scams",
        "title": "Lottery & Prize Scams",
        "how_it_works": (
            "Messages congratulate victims on winning a cash prize, smartphone, or international draw they never entered, "
            "then demand 'tax', 'customs clearance', or 'processing charges' before payout."
        ),
        "warning_signs": [
            "You do not recall entering any contest or sweepstakes.",
            "Winner notice arrives via ordinary email, SMS, or messaging forward.",
            "Payment is requested before you can receive the supposed prize.",
        ],
        "prevention": [
            "If you did not buy a ticket or enter officially, you cannot win a lottery.",
            "Delete the message without replying or clicking links—replying confirms your number is active.",
            "Never transfer taxes or courier fees upfront for an unverified prize.",
        ],
    },
    {
        "id": "shopping-scams",
        "title": "Online Shopping Scams",
        "how_it_works": (
            "Clone storefronts advertise trending electronics, sneakers, or fashion at 80–90% discounts using social media ads. "
            "After receiving prepaid payment, sellers either disappear or ship empty/worthless items."
        ),
        "warning_signs": [
            "Extreme discounts far below market price paired with countdown timers.",
            "Only prepaid bank transfer/UPI accepted—no cash-on-delivery or buyer protection.",
            "Recently created domain with copied product images and no verified customer reviews.",
        ],
        "prevention": [
            "Check independent reviews outside the store's own website before ordering.",
            "Inspect return/refund terms, contact details, and exact domain spelling.",
            "Be skeptical of 'flash deals' linked straight from social media ads.",
        ],
    },
    {
        "id": "social-media-scams",
        "title": "Social Media Scams",
        "how_it_works": (
            "Impersonators clone friends' profiles or run hijacked accounts to beg for emergency loans, pitch fake crypto/investment "
            "groups, or send viral links asking users to 'vote' or 'watch this video' to steal logins."
        ),
        "warning_signs": [
            "Urgent DM from a friend asking for money to be sent to a stranger's account.",
            "Direct message containing only a vague link like 'Is this you in this video?'.",
            "Sponsored posts guaranteeing daily profits or fake celebrity endorsements.",
        ],
        "prevention": [
            "Always call your friend directly on a known number before sending money.",
            "Never enter your social media password on a page opened from a DM link.",
            "Enable 2FA and report impersonation profiles directly inside the platform.",
        ],
    },
    {
        "id": "fake-websites",
        "title": "Fake & Look-Alike Websites",
        "how_it_works": (
            "Attackers register typosquatted domains that closely resemble banks, universities, courier companies, or government portals. "
            "They copy CSS styling to harvest login credentials, card numbers, and personal documents."
        ),
        "warning_signs": [
            "Subtle spelling swaps such as 'rn' instead of 'm', extra hyphens, or unusual endings (.xyz, .top).",
            "Heavy pressure banners, broken footer links, or grammar mistakes.",
            "Website arrived via an unsolicited SMS, ad link, or QR sticker.",
        ],
        "prevention": [
            "Bookmark your bank, email, and university portals instead of searching or clicking links.",
            "Check the root domain carefully (the part immediately before '.com', '.edu', '.gov', etc.).",
            "Remember that a padlock icon (HTTPS) only secures the connection—fake sites can have padlocks too.",
        ],
    },
]

LEARNING_MODULES: List[Dict[str, Any]] = [
    {
        "id": "mod_intro",
        "number": "01",
        "title": "Introduction to Cybersecurity",
        "duration": "5 min read",
        "summary": "Understand what cybersecurity protects, the CIA triad, and why everyday habits matter.",
        "explanation": (
            "Cybersecurity is the practice of protecting computers, smartphones, networks, and personal information from "
            "unauthorized access, theft, or disruption. Security is built on three simple pillars called the CIA Triad: "
            "Confidentiality (keeping private data private), Integrity (ensuring data is accurate and unaltered), and "
            "Availability (ensuring your files and services remain accessible when you need them)."
        ),
        "key_points": [
            "Most breaches succeed because of everyday human habits or unpatched software—not movie-style hacking.",
            "Anyone who uses email, banking, social media, or smartphones is a potential target.",
            "Defense-in-depth means layering simple safeguards: strong passwords, 2FA, updates, and caution.",
        ],
        "recommendations": [
            "List your 5 most important accounts (email, banking, college portal, cloud storage, phone ID).",
            "Verify each account has a unique password and recovery options you control.",
            "Complete the remaining CyberSafe modules and test yourself in the Quiz.",
        ],
    },
    {
        "id": "mod_passwords",
        "number": "02",
        "title": "Password Security",
        "duration": "6 min read",
        "summary": "Create resilient passphrases, avoid reuse, and strengthen logins with 2FA.",
        "explanation": (
            "Passwords remain the front door to most digital accounts. Automated cracking tools guess short words and "
            "leaked passwords effortlessly, while long unique passphrases remain dramatically harder to break. Pairing "
            "every key account with Two-Factor Authentication stops attackers even if a password leaks in a breach."
        ),
        "key_points": [
            "Length matters more than clever substitutions like replacing 'a' with '@' in a short word.",
            "Password reuse causes domino failures: one small site's breach can expose your email and bank.",
            "Authenticator apps provide stronger 2FA than SMS codes where supported.",
        ],
        "recommendations": [
            "Use 12–16+ character passphrases or a reputable password manager.",
            "Enable 2FA on email, social media, and banking accounts today.",
            "Practice testing fake example passwords in the CyberSafe Password Strength Checker.",
        ],
    },
    {
        "id": "mod_phishing",
        "number": "03",
        "title": "Phishing Awareness",
        "duration": "7 min read",
        "summary": "Spot urgency cues, deceptive senders, and suspicious links across email and SMS.",
        "explanation": (
            "Phishing succeeds by rushing your judgment. Whether disguised as a bank alert, internship offer, or professor's "
            "message, deceptive messages share predictable clues: emotional urgency, mismatched sender addresses, "
            "look-alike URLs, and unusual requests for credentials or payments."
        ),
        "key_points": [
            "Display names can be faked easily—always inspect the actual email address.",
            "Never judge a link by its clickable anchor text alone; check the real destination URL.",
            "Real organizations do not ask for passwords or OTPs through links or phone calls.",
        ],
        "recommendations": [
            "Open official apps or typed bookmarks whenever you receive an urgent account notice.",
            "Report phishing emails using your email client's 'Report phishing' button.",
            "Practice evaluating sample messages in the Phishing Awareness Lab.",
        ],
    },
    {
        "id": "mod_browsing",
        "number": "04",
        "title": "Safe Internet Browsing",
        "duration": "5 min read",
        "summary": "Recognize safe websites, avoid risky downloads, and stay cautious on public Wi-Fi.",
        "explanation": (
            "Everyday browsing exposes devices to fake storefronts, malicious ads, drive-by downloads, and risky public "
            "networks. Simple verification habits—keeping browsers patched, verifying root domain names, and avoiding "
            "cracked software—prevent the majority of web-based compromises."
        ),
        "key_points": [
            "HTTPS encrypts data in transit, but scam websites can also use HTTPS certificates.",
            "Free pirated software and cracked games are one of the top carriers of malware and ransomware.",
            "Public Wi-Fi networks should not be trusted for sensitive banking without extra protection.",
        ],
        "recommendations": [
            "Keep your browser auto-updating and remove unnecessary extensions.",
            "Check file extensions before opening downloads—be wary of unexpected '.exe', '.scr', or '.apk' files.",
            "Switch to mobile data for sensitive transactions when away from home.",
        ],
    },
    {
        "id": "mod_social",
        "number": "05",
        "title": "Social Media Safety",
        "duration": "5 min read",
        "summary": "Limit oversharing, spot profile impersonation, and lock down privacy settings.",
        "explanation": (
            "Information shared casually on social media—birthdays, school history, family names, travel plans—helps "
            "attackers guess security questions and craft convincing scams. Reviewing privacy settings keeps you in "
            "control of your digital footprint."
        ),
        "key_points": [
            "Even harmless-looking quizzes and polls can harvest personal details used in account recovery.",
            "Cloned accounts copy a friend's profile photo to request emergency transfers via DM.",
            "Once posted publicly, screenshots can circulate permanently even after you delete the original.",
        ],
        "recommendations": [
            "Review account privacy settings every few months and hide personal contact info.",
            "Enable login alerts and 2FA on all social platforms.",
            "Call friends directly on a verified phone number before replying to financial requests.",
        ],
    },
    {
        "id": "mod_payments",
        "number": "06",
        "title": "Online Payment Safety",
        "duration": "6 min read",
        "summary": "Stay protected across UPI, QR codes, debit/credit cards, and online shopping.",
        "explanation": (
            "Digital payments are fast and convenient—which also makes irreversible scams costly. Knowing the difference "
            "between paying and receiving, refusing remote-access apps during payment support, and double-checking merchant "
            "names protects your money."
        ),
        "key_points": [
            "You NEVER enter a UPI PIN or scan a QR code to receive money.",
            "Always verify the registered recipient name on screen before confirming any payment.",
            "Immediate alerts and low daily transaction limits reduce potential losses quickly.",
        ],
        "recommendations": [
            "Set sensible daily UPI and card spending limits in your official banking app.",
            "Avoid saving cards on unfamiliar retail websites.",
            "Report unauthorized transactions to your bank immediately using the official app/helpline.",
        ],
    },
    {
        "id": "mod_privacy",
        "number": "07",
        "title": "Privacy Protection",
        "duration": "5 min read",
        "summary": "Minimize data exposure, manage app permissions, and maintain clean backups.",
        "explanation": (
            "Digital privacy means deciding who gets access to your location, microphone, contacts, identity documents, "
            "and browsing activity. Reducing unnecessary permissions and keeping regular offline backups protects both "
            "your privacy and your ability to recover smoothly from loss or theft."
        ),
        "key_points": [
            "Data minimization: share only the information strictly required to use a legitimate service.",
            "Review mobile app permissions periodically—revoke access to contacts, camera, or location when unneeded.",
            "Backups turn potential ransomware or lost-phone disasters into manageable inconveniences.",
        ],
        "recommendations": [
            "Delete dormant accounts you no longer use.",
            "Keep automatic encrypted backups enabled for important documents and photos.",
            "Mask sensitive digits on shared document copies whenever permitted.",
        ],
    },
]

PHISHING_SCENARIOS: List[Dict[str, Any]] = [
    {
        "id": "scn_bank_sms",
        "channel": "SMS Text Message",
        "title": "Urgent Bank KYC Suspension Notice",
        "sender": "VK-ALERTS-9821 (Unverified short code)",
        "subject": "SMS Alert",
        "body": (
            "Dear Customer, Your bank account KYC has EXPIRED today! Your netbanking and debit card will be "
            "PERMANENTLY BLOCKED within 2 hours. Update immediately at: hxxp://secure-bank-kyc-update.example/login "
            "or call our executive at 90000-XXXXX. Do not ignore this message."
        ),
        "is_phishing": True,
        "correct_verdict": "Suspicious / Phishing",
        "available_flags": [
            "Urgent threat or short countdown deadline",
            "Look-alike or non-official link domain",
            "Generic greeting ('Dear Customer')",
            "Unverified sender address or phone number",
            "Requests sensitive credential, PIN, or OTP action",
            "Too-good-to-be-true reward or offer",
        ],
        "red_flags": [
            "Urgent threat or short countdown deadline",
            "Look-alike or non-official link domain",
            "Generic greeting ('Dear Customer')",
            "Unverified sender address or phone number",
        ],
        "explanation": (
            "This is a classic KYC phishing SMS. Banks do not permanently block accounts in 2 hours through random links "
            "hosted on unofficial domains like 'secure-bank-kyc-update.example'."
        ),
        "safe_action": "Delete the SMS without clicking the link or calling the number. Check your KYC status directly inside your official banking app or at a branch.",
    },
    {
        "id": "scn_fake_job",
        "channel": "Email",
        "title": "Remote Part-Time Job Offer",
        "sender": "hr.hiring.team2026@freemail-example.net",
        "subject": "Congratulations! Selected for Work From Home (Instant Start)",
        "body": (
            "Hello Candidate, Our global HR team reviewed your profile and selected you for a flexible Work From Home "
            "data-review role paying 3,500 per day for just 30 minutes of work! No interview needed. To reserve your "
            "onboarding kit and unlock your portal ID, simply transfer a refundable 1,200 registration fee before 6 PM today."
        ),
        "is_phishing": True,
        "correct_verdict": "Suspicious / Phishing",
        "available_flags": [
            "Urgent threat or short countdown deadline",
            "Look-alike or non-official link domain",
            "Generic greeting ('Dear Customer')",
            "Unverified sender address or phone number",
            "Requests upfront fee or payment",
            "Too-good-to-be-true reward or offer",
        ],
        "red_flags": [
            "Urgent threat or short countdown deadline",
            "Unverified sender address or phone number",
            "Requests upfront fee or payment",
            "Too-good-to-be-true reward or offer",
        ],
        "explanation": (
            "This combines fake job bait with advance-fee fraud. High guaranteed daily pay with zero interview, "
            "a free-mail sender address, and an upfront registration fee are strong scam indicators."
        ),
        "safe_action": "Ignore the message, do not transfer any fee, and verify real openings solely on official corporate career sites.",
    },
    {
        "id": "scn_upi_collect",
        "channel": "Messaging App Chat",
        "title": "Marketplace Buyer Payment Request",
        "sender": "Unknown Buyer (+00 91234-XXXXX)",
        "subject": "Payment for your second-hand textbook",
        "body": (
            "Hi! I agree to buy your textbook at full price. I am sending a QR code / payment request right now. "
            "Please open your UPI app, scan this code, and ENTER YOUR UPI PIN to receive the amount directly into your bank account. "
            "Please hurry, the courier is waiting outside."
        ),
        "is_phishing": True,
        "correct_verdict": "Suspicious / Phishing",
        "available_flags": [
            "Urgent threat or short countdown deadline",
            "Requests sensitive credential, PIN, or OTP action",
            "Claims PIN/QR scan is required to receive money",
            "Unverified sender address or phone number",
            "Generic greeting ('Dear Customer')",
        ],
        "red_flags": [
            "Urgent threat or short countdown deadline",
            "Requests sensitive credential, PIN, or OTP action",
            "Claims PIN/QR scan is required to receive money",
        ],
        "explanation": (
            "This is a textbook UPI scam. You NEVER have to scan a QR code or enter your UPI PIN to receive money—entering "
            "your PIN authorizes an outgoing debit from your account."
        ),
        "safe_action": "Refuse to scan the code or share your PIN. Decline any unexpected collect request and insist on direct verified payment.",
    },
    {
        "id": "scn_uni_notice",
        "channel": "Email",
        "title": "Routine College Library Reminder",
        "sender": "library-noreply@college.edu",
        "subject": "Friendly Reminder: Book Due in 3 Days",
        "body": (
            "Hello Ananya, This is an automated reminder that 'Introduction to Computer Networks' is due on Friday, "
            "18 October. You may renew it in person at the central library desk or by logging directly into the "
            "campus library portal you normally use. No payment or password is required by email."
        ),
        "is_phishing": False,
        "correct_verdict": "Likely Legitimate",
        "available_flags": [
            "Urgent threat or short countdown deadline",
            "Look-alike or non-official link domain",
            "Requests sensitive credential, PIN, or OTP action",
            "Unverified sender address or phone number",
            "Too-good-to-be-true reward or offer",
        ],
        "red_flags": [],
        "explanation": (
            "This message displays legitimate traits: it uses a verified institutional domain, addresses the recipient by name, "
            "applies no panic tactics, includes no suspicious links, and explicitly asks you to use the normal portal directly."
        ),
        "safe_action": "Even with legitimate-looking notices, type your campus portal address directly (or use a saved bookmark) to check your due date.",
    },
    {
        "id": "scn_parcel_sms",
        "channel": "SMS Text Message",
        "title": "Failed Parcel Delivery Fee Notice",
        "sender": "courier-help@delivery-reschedule.example",
        "subject": "Action Required: Package Held at Warehouse",
        "body": (
            "Dear Customer, Your parcel could not be delivered due to an incomplete address. Pay a small redelivery fee "
            "using your debit card within 12 hours at hxxp://delivery-reschedule.example/pay or the package will be destroyed."
        ),
        "is_phishing": True,
        "correct_verdict": "Suspicious / Phishing",
        "available_flags": [
            "Urgent threat or short countdown deadline",
            "Look-alike or non-official link domain",
            "Generic greeting ('Dear Customer')",
            "Requests upfront fee or payment",
            "Unverified sender address or phone number",
        ],
        "red_flags": [
            "Urgent threat or short countdown deadline",
            "Look-alike or non-official link domain",
            "Generic greeting ('Dear Customer')",
            "Requests upfront fee or payment",
            "Unverified sender address or phone number",
        ],
        "explanation": (
            "Fake parcel redelivery messages try to capture debit/credit card numbers under the guise of a tiny fee. "
            "The short deadline, generic greeting, and unfamiliar domain are key warning signs."
        ),
        "safe_action": "Check your actual orders directly inside the shopping website or official courier app using your tracking ID.",
    },
    {
        "id": "scn_security_receipt",
        "channel": "Email",
        "title": "Scheduled Software Maintenance Advisory",
        "sender": "it-support@campus.edu",
        "subject": "Notice: Planned Portal Maintenance This Sunday",
        "body": (
            "Dear Students and Staff, The student portal will undergo scheduled maintenance this Sunday from 2:00 AM to "
            "4:00 AM. During this window, login access will be temporarily unavailable. No action is needed from your side, "
            "and IT Support will never ask for your password or OTP."
        ),
        "is_phishing": False,
        "correct_verdict": "Likely Legitimate",
        "available_flags": [
            "Urgent threat or short countdown deadline",
            "Look-alike or non-official link domain",
            "Requests sensitive credential, PIN, or OTP action",
            "Requests upfront fee or payment",
            "Too-good-to-be-true reward or offer",
        ],
        "red_flags": [],
        "explanation": (
            "This notice is informational and asks for zero clicks, zero credentials, and zero payments. It reminds users "
            "that IT Support will never request passwords or OTPs—matching standard defensive communication."
        ),
        "safe_action": "Note the maintenance window. Always double-check independently if a future follow-up ever asks you to sign in via a link.",
    },
]

QUIZ_QUESTIONS: List[Dict[str, Any]] = [
    {
        "topic": "Phishing",
        "question": "You receive an urgent email claiming your bank account will be locked in 2 hours unless you click a link and sign in. What is the safest action?",
        "options": [
            "Click the link quickly and enter your password before the deadline",
            "Ignore the link and open your bank's official app or typed website directly",
            "Reply to the email with your account number to confirm it is real",
            "Forward the link to friends to ask if it works for them",
        ],
        "answer_index": 1,
        "explanation": "Urgent deadlines and embedded login links are classic phishing tactics. Always visit official apps or bookmarked websites independently.",
    },
    {
        "topic": "Passwords",
        "question": "Which of the following is the strongest example of a password habit?",
        "options": [
            "Using 'Password123!' on all accounts so it is easy to remember",
            "Using your name and birth year because nobody guesses it",
            "Using a unique, long passphrase (12+ characters) for each important account",
            "Changing a single letter of the same password for different websites",
        ],
        "answer_index": 2,
        "explanation": "Long, unique passphrases dramatically resist guessing and prevent credential-stuffing attacks across breached sites.",
    },
    {
        "topic": "Online Payments",
        "question": "A stranger buying your old laptop online sends a QR code and tells you to enter your UPI PIN to receive payment. What should you do?",
        "options": [
            "Scan the QR code and enter your PIN to accept the funds",
            "Enter your PIN twice in case the first transfer fails",
            "Refuse immediately—a UPI PIN is only required to send money, never to receive it",
            "Share your OTP instead of your UPI PIN",
        ],
        "answer_index": 2,
        "explanation": "Entering a UPI PIN always authorizes sending money out of your account, never receiving money.",
    },
    {
        "topic": "Authentication",
        "question": "What is the main advantage of enabling Two-Factor Authentication (2FA)?",
        "options": [
            "It lets you use short 4-character passwords safely",
            "It adds a second verification step so a leaked password alone is not enough to log in",
            "It automatically removes malware from your phone",
            "It makes public Wi-Fi completely encrypted",
        ],
        "answer_index": 1,
        "explanation": "2FA requires a second factor (like an authenticator code or security key), stopping attackers who only possess your password.",
    },
    {
        "topic": "Social Engineering",
        "question": "A caller claiming to be from 'customer security' reads your name and asks you to share the 6-digit OTP that just arrived on your phone. What should you do?",
        "options": [
            "Share the OTP since they already knew your name",
            "Hang up and never share the OTP—legitimate support never asks for it",
            "Read back only the first 4 digits",
            "Install the screen-sharing app they recommend",
        ],
        "answer_index": 1,
        "explanation": "Attackers often gather names from leaks or social media. OTPs must never be shared with anyone over phone or chat.",
    },
    {
        "topic": "Malware & Ransomware",
        "question": "Which backup strategy offers the strongest recovery protection against ransomware?",
        "options": [
            "Keeping all files in one folder on your desktop",
            "Using the same external drive plugged into your PC all day",
            "Keeping regular offline/isolated backups separate from your main device",
            "Emailing your passwords to yourself",
        ],
        "answer_index": 2,
        "explanation": "Ransomware encrypts connected drives as well as local files. An offline or versioned cloud backup lets you restore data cleanly.",
    },
    {
        "topic": "Safe Browsing",
        "question": "Does a padlock icon (HTTPS) in the browser address bar guarantee that a website is trustworthy and not a scam?",
        "options": [
            "Yes, scammers cannot obtain HTTPS certificates",
            "Yes, it proves the government verified the store",
            "No, HTTPS only encrypts the connection—scam and phishing sites can also use HTTPS",
            "No, HTTPS only works on mobile phones",
        ],
        "answer_index": 2,
        "explanation": "HTTPS protects data from eavesdropping in transit, but anyone—including phishing operators—can enable HTTPS. Always check the actual domain name.",
    },
    {
        "topic": "Phishing",
        "question": "Which detail is the most reliable clue when checking if an email really came from a university or bank?",
        "options": [
            "The colorful company logo at the top of the email",
            "The full sender email address domain behind the display name",
            "The polite greeting line at the start of the message",
            "A bold signature reading 'Official Security Department'",
        ],
        "answer_index": 1,
        "explanation": "Logos, display names, and signatures can be copied easily; inspecting the actual sender domain helps reveal spoofed messages.",
    },
    {
        "topic": "Scam Awareness",
        "question": "A work-from-home offer promises high daily pay with no interview, but asks for a 'refundable registration fee' first. This is most likely:",
        "options": [
            "A normal corporate onboarding policy",
            "A fake job / advance-fee scam",
            "An official scholarship verification check",
            "A standard software licensing step",
        ],
        "answer_index": 1,
        "explanation": "Legitimate employers do not ask job applicants to pay upfront registration, deposit, or equipment fees.",
    },
    {
        "topic": "Public Wi-Fi",
        "question": "When using open public Wi-Fi in a cafe or airport, which action is safest?",
        "options": [
            "Logging into online banking without caution",
            "Enabling automatic file sharing so downloads go faster",
            "Avoiding sensitive logins or switching to mobile data / a trusted VPN",
            "Connecting to any network named 'Free_Fast_WiFi_NoPassword'",
        ],
        "answer_index": 2,
        "explanation": "Open public networks can expose traffic or host rogue 'evil twin' hotspots. Use mobile data or a reputable VPN for sensitive tasks.",
    },
    {
        "topic": "Software Updates",
        "question": "Why is it important to install operating system and browser updates promptly?",
        "options": [
            "Updates mainly change wallpaper colors",
            "Updates patch newly discovered security vulnerabilities that attackers actively exploit",
            "Updates permanently eliminate the need for passwords",
            "Updates prevent phishing emails from ever arriving",
        ],
        "answer_index": 1,
        "explanation": "Security patches close known bugs and flaws before malware or attackers can exploit them to compromise devices.",
    },
    {
        "topic": "Social Media Privacy",
        "question": "Which item is safest to avoid posting publicly on social media?",
        "options": [
            "A photo of a sunset you took at a park",
            "A clear photo of your boarding pass, ID card, or debit card",
            "A book recommendation you enjoyed",
            "A public coding tutorial link",
        ],
        "answer_index": 1,
        "explanation": "IDs, boarding passes, and cards expose barcodes, numbers, and personal data useful for identity theft and account hijacking.",
    },
    {
        "topic": "Mobile Security",
        "question": "A free flashlight app you downloaded asks for permission to read your SMS messages and access your contacts. What should you do?",
        "options": [
            "Approve all permissions so the flashlight is brighter",
            "Deny the unnecessary permissions and consider uninstalling the app",
            "Send the developer your email password as verification",
            "Keep the app only if it has lots of ads",
        ],
        "answer_index": 1,
        "explanation": "Applying least privilege to app permissions limits data harvesting and protects sensitive SMS OTPs from malicious apps.",
    },
    {
        "topic": "Online Payments",
        "question": "You searched online for a bank's customer care number and dialed a number from a social media comment. The person asks you to install AnyDesk to process a refund. What is happening?",
        "options": [
            "Standard fast-track refund assistance",
            "A fake customer care scam attempting remote access to steal money",
            "An official bank verification requirement",
            "Normal mobile screen calibration",
        ],
        "answer_index": 1,
        "explanation": "Scammers plant fake helpline numbers and use remote-control apps to watch OTPs and drain banking sessions.",
    },
    {
        "topic": "Malware & Ransomware",
        "question": "Which source is the safest place to download Android or desktop software?",
        "options": [
            "Random APK or cracked software download websites",
            "Links sent by unknown senders on messaging apps",
            "Official app stores and verified vendor websites",
            "Pop-up ads claiming your device has 14 viruses",
        ],
        "answer_index": 2,
        "explanation": "Official stores and verified vendor sites apply screening and reduce the risk of trojans, spyware, and ransomware.",
    },
    {
        "topic": "Data Breaches",
        "question": "If a shopping website you use announces a data breach, what should you do first?",
        "options": [
            "Do nothing unless you lose your phone",
            "Change your password on that site AND any other account where you reused it, and enable 2FA",
            "Post your account details online to warn others",
            "Reuse an older password from five years ago",
        ],
        "answer_index": 1,
        "explanation": "Changing compromised passwords immediately—and removing reuse on other accounts—stops credential stuffing attacks.",
    },
    {
        "topic": "Authentication",
        "question": "You unexpectedly receive multiple 2FA push approval notifications asking 'Are you trying to sign in?' while you are asleep. What should you do?",
        "options": [
            "Tap Approve to make the notifications stop",
            "Deny the requests, change your password right away, and review active sessions",
            "Ignore them and silence your phone",
            "Forward the notification screenshot to a stranger",
        ],
        "answer_index": 1,
        "explanation": "Repeated prompts indicate 'MFA fatigue'—an attacker likely already has your password and is trying to trick you into approving access.",
    },
    {
        "topic": "Scam Awareness",
        "question": "What does the core cybersecurity principle 'Think before you click' encourage you to do?",
        "options": [
            "Avoid using the internet entirely",
            "Pause to verify unexpected senders, URLs, urgency, and payment requests before acting",
            "Click every link first to see if it looks nice",
            "Rely solely on antivirus software to block all scams",
        ],
        "answer_index": 1,
        "explanation": "Even brief verification—checking sender domains, pausing on urgency, and confirming via official channels—defeats most social engineering attacks.",
    },
]

ABOUT_CONTENT: Dict[str, Any] = {
    "intro": (
        "CyberSafe is an educational digital safety and cybersecurity awareness portal built to help students, "
        "families, and everyday internet users recognize online threats, avoid common scams, and practice safer digital habits."
    ),
    "purpose": (
        "Many cybersecurity incidents affect ordinary users simply because defensive knowledge is often hidden behind "
        "dense technical jargon. CyberSafe translates essential security principles into clear, practical, beginner-friendly guides and interactive exercises."
    ),
    "why_it_matters": (
        "Daily life relies on smartphones, UPI payments, email, cloud storage, and social media. Understanding phishing clues, "
        "password hygiene, payment safety, and privacy settings significantly lowers the risk of financial loss and account compromise."
    ),
    "objectives": [
        "Explain common cyber threats (phishing, malware, ransomware, social engineering, data breaches) in plain language.",
        "Equip learners with actionable safety habits across passwords, 2FA, browsing, payments, and mobile devices.",
        "Provide a safe, non-malicious environment to practice spotting suspicious messages and evaluating sample passwords.",
        "Help learners measure progress through self-paced modules and an interactive 18-question cybersecurity quiz.",
    ],
    "scope_notice": (
        "CyberSafe is an educational college project built purely with Python, Streamlit, local JSON storage, and bcrypt password hashing. "
        "It does not collect real banking data, OTPs, or production credentials, and it does not include any administrator login or external cloud database."
    ),
}
