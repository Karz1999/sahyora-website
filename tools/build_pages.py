"""Build the service pages and sitemap for sahyoraworks.com.

Edit the SERVICES list below, then run from the repository root:

    python tools/build_pages.py

It writes services/index.html, services/<slug>/index.html and sitemap.xml.
Commit the generated files: GitHub Pages serves them as they are.
"""
import datetime
import html
import json
import pathlib

SITE = "https://sahyoraworks.com/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
TODAY = datetime.date.today().isoformat()
LOGO = SITE + "assets/img/sahyora-logo.jpg"
PHONE_MAIN = ("+918867827244", "+91 88678 27244")

DISTRICT_TOWNS = ["Chikkamagaluru town", "Mudigere", "Kadur", "Tarikere", "Birur", "Koppa", "Sringeri",
                  "N.R. Pura", "Kalasa", "Aldur", "Balehonnur", "Ajjampura"]
DIGITAL_AREAS = DISTRICT_TOWNS + ["Hassan", "Shivamogga", "Bengaluru", "Anywhere in Karnataka", "Online, anywhere in India"]
CIVIL_AREAS = DISTRICT_TOWNS + ["Other places in Karnataka: ask us"]

DIGITAL_STEPS = [
    ("Discover", "A call or visit to understand your business, your customers and what you want more of."),
    ("Plan and design", "We show you the plan, pages or creatives before anything goes live."),
    ("Build and launch", "We build it, test it on real phones and connect it to WhatsApp, Google and your social pages."),
    ("Grow", "Monthly updates and a simple report of visits, calls, messages and leads."),
]
LABOUR_STEPS = [
    ("Tell us the work", "Call or WhatsApp us with the type of work, how many people you need, the place and the dates."),
    ("Get the rate", "We confirm who is available and the rate before anyone comes to your site."),
    ("Work starts", "The workers come to your site on the agreed date."),
    ("Stay in touch", "If you need more people, fewer people or extra days, tell us and we'll work it out with you."),
]
CIVIL_STEPS = [
    ("Site visit", "We visit the site, listen to what you need and check the ground, access and budget."),
    ("Plan and estimate", "Drawings, 3D views and a clear estimate, so you know what you are paying for before work starts."),
    ("Work on site", "Our own team and machinery, with regular updates and site supervision."),
    ("Handover", "We finish, clean up and hand over, and stay available if anything needs attention later."),
]

# ---------------------------------------------------------------------------
# Content. Keep it true: no prices, numbers or claims you can't stand behind.
# ---------------------------------------------------------------------------
SERVICES = [
    # ------------------------------ DIGITAL ------------------------------
    dict(
        slug="website-development-chikkamagaluru", group="digital", short="Website development",
        title="Website Development Company in Chikmagalur (Chikkamagaluru) | Sahyora",
        desc="Website development and web design in Chikkamagaluru (Chikmagalur) for homestays, resorts, coffee estates, shops, clinics, schools and builders. Mobile-first, fast and ready for Google.",
        h1=("Website development", "in Chikmagalur"), kn="ಚಿಕ್ಕಮಗಳೂರಿನಲ್ಲಿ ವೆಬ್‌ಸೈಟ್ ವಿನ್ಯಾಸ ಮತ್ತು ಅಭಿವೃದ್ಧಿ",
        lead="Fast, mobile-first websites for businesses in Chikkamagaluru and across Karnataka, built to show up on Google and turn visitors into calls, WhatsApp messages and bookings.",
        about=[
            "Most of your customers will find you on a phone. They search on Google, open the first few results and decide in seconds. A slow or outdated website loses that customer to the next one on the list.",
            "Sahyora designs and builds websites for homestays and resorts, coffee estates, shops, clinics, schools, restaurants, builders and service businesses in and around Chikkamagaluru (Chikmagalur). Every site is made for small screens first, loads quickly, and has WhatsApp, call and direction buttons where people need them.",
            "We also set up the basics Google needs to understand your site: page titles and descriptions, a sitemap, structured data and Google Search Console, so your site can start appearing for searches in your area.",
        ],
        included=[
            ("Business websites", "A clear site that explains what you do, shows your work and makes it easy to call or message you."),
            ("Homestay and resort websites", "Rooms, photos, experiences and a booking or enquiry button that goes straight to WhatsApp."),
            ("Landing pages", "Single pages for an offer, an event or an ad campaign, built to get enquiries."),
            ("Online stores", "Sell coffee, spices, produce or products online with UPI and card payments."),
            ("Website redesign", "Turn an old, slow site into a modern one without losing what already works on Google."),
            ("SEO-ready setup", "Titles, descriptions, sitemap, structured data and Search Console connected from day one."),
        ],
        for_whom=["Homestays, resorts and estate stays", "Coffee estates and planters", "Shops and showrooms", "Clinics and hospitals",
                  "Schools, colleges and coaching centres", "Restaurants and cafés", "Builders, contractors and architects", "Any local service business"],
        faqs=[
            ("How long does a business website take?", "A simple business website is usually ready in a few weeks. After the first call we give you a fixed date and a fixed price."),
            ("Will my website work on mobile phones?", "Yes. We design for phones first and test every site on real Android phones and iPhones before it goes live."),
            ("Can you also get my website on Google?", "Yes. Every site is set up for search from the start, and we can continue with monthly SEO and Google Business Profile work if you want to rank higher."),
            ("Do you handle the domain and hosting?", "Yes. We can register your domain, host the site and look after updates, backups and small edits every month."),
        ],
        related=["seo-services-chikkamagaluru", "website-hosting-maintenance", "google-business-profile-whatsapp-business", "logo-design-branding-chikkamagaluru"],
        wa="Hello Sahyora team, I'd like a website for my business. Can we talk?",
    ),
    dict(
        slug="app-development-chikkamagaluru", group="digital", short="App development",
        title="App Development Company in Chikmagalur | Android & iOS | Sahyora",
        desc="Android and iPhone app development in Chikkamagaluru for bookings, orders, loyalty and delivery, with UPI payments, order tracking and push notifications.",
        h1=("App development in Chikmagalur", "for Android and iPhone"), kn="ಆಂಡ್ರಾಯ್ಡ್ ಮತ್ತು ಐಫೋನ್ ಆ್ಯಪ್ ಅಭಿವೃದ್ಧಿ",
        lead="Booking, ordering and loyalty apps your customers keep on their phones, with UPI payments, order tracking and push notifications.",
        about=[
            "An app gives regular customers a faster way to order, book and come back. It also lets you reach them directly with a notification instead of paying for every ad.",
            "Sahyora builds Android and iOS apps for local businesses in Chikkamagaluru and across Karnataka: coffee and produce sellers, restaurants, homestays, clinics, schools and service businesses. We plan the app with you, design every screen, build it, and publish it on Google Play and the App Store.",
        ],
        included=[
            ("Booking apps", "Rooms, tables, appointments, classes or site visits, booked and confirmed in a few taps."),
            ("Ordering and delivery apps", "Product catalogue, cart, UPI payments and order tracking."),
            ("Loyalty and offers", "Points, coupons and push notifications that bring customers back."),
            ("Business dashboards", "See orders, bookings and sales from your own phone."),
            ("Play Store and App Store publishing", "We prepare the listings, screenshots and submissions for you."),
            ("Updates and support", "Bug fixes, new features and updates for new phone versions."),
        ],
        for_whom=["Coffee, spice and produce sellers", "Restaurants and cloud kitchens", "Homestays and resorts", "Clinics and diagnostic centres",
                  "Schools and coaching centres", "Shops with regular customers"],
        faqs=[
            ("Do you build apps for both Android and iPhone?", "Yes. We build for both, and publish to Google Play and the Apple App Store."),
            ("Can customers pay inside the app?", "Yes. We can add UPI, card and wallet payments through a payment gateway of your choice."),
            ("Do I need a website as well as an app?", "Usually yes. A website helps new customers find you on Google, and the app keeps regular customers coming back. We can build both and connect them."),
        ],
        related=["website-development-chikkamagaluru", "google-meta-ads-chikkamagaluru", "website-hosting-maintenance"],
        wa="Hello Sahyora team, I'm interested in an app for my business. Can we talk?",
    ),
    dict(
        slug="seo-services-chikkamagaluru", group="digital", short="SEO services",
        title="SEO Services in Chikkamagaluru | Local SEO & Google Maps Ranking | Sahyora",
        desc="SEO services in Chikkamagaluru (Chikmagalur): local SEO, Google Maps ranking, on-page SEO, content and monthly reports, so people searching near you find your business first.",
        h1=("SEO services", "in Chikkamagaluru"), kn="ಚಿಕ್ಕಮಗಳೂರಿನಲ್ಲಿ ಎಸ್‌ಇಒ ಸೇವೆಗಳು",
        lead="Rank for the searches your customers type every day, on Google Search and Google Maps, so the calls and direction requests come to you.",
        about=[
            "When someone searches \"homestay near Chikkamagaluru\", \"clinic in Mudigere\" or \"construction company Chikmagalur\", most of the clicks go to the first few results and the Google Maps pack. Search engine optimisation (SEO) is the work that gets your business into those places, and keeps it there.",
            "Sahyora handles local SEO for businesses across Chikkamagaluru district and Karnataka. We find the words your customers actually search, fix your website so Google understands it, build out your Google Business Profile, and help you collect genuine reviews. Every month you get a simple report of what changed: rankings, visits, calls and direction requests.",
        ],
        included=[
            ("Keyword research", "The real searches people in your area type, in English and Kannada spellings."),
            ("On-page SEO", "Titles, descriptions, headings, content and internal links on every important page."),
            ("Technical SEO", "Speed, mobile layout, sitemap, structured data, indexing and Search Console fixes."),
            ("Local SEO and Google Maps", "Google Business Profile, categories, photos, posts and consistent business details across the web."),
            ("Reviews", "A simple way for happy customers to leave Google reviews, and help replying to them."),
            ("Monthly reports", "Rankings, visits, calls and leads in plain language."),
        ],
        for_whom=["Homestays, resorts and tour operators", "Clinics, hospitals and labs", "Shops and showrooms", "Builders and contractors",
                  "Schools and coaching centres", "Any business that wants more calls from Google"],
        faqs=[
            ("How long does SEO take to work?", "Local SEO usually starts showing movement within a few weeks to a few months, depending on your competition and how much work your website and Google profile need. We report progress every month so you can see it."),
            ("Do you guarantee the #1 position on Google?", "No honest agency can guarantee a position, because Google decides the rankings. We do the work that Google rewards and show you the results every month."),
            ("Is SEO different from Google Ads?", "Yes. Ads appear as soon as you pay and stop when you stop paying. SEO takes longer but keeps bringing visitors without paying per click. Many businesses use both."),
        ],
        related=["google-business-profile-whatsapp-business", "google-meta-ads-chikkamagaluru", "website-development-chikkamagaluru"],
        wa="Hello Sahyora team, I'd like to rank higher on Google. Can we talk about SEO?",
    ),
    dict(
        slug="google-meta-ads-chikkamagaluru", group="digital", short="Google & Meta ads",
        title="Digital Marketing Agency in Chikkamagaluru | Google, Facebook & Instagram Ads | Sahyora",
        desc="Digital marketing in Chikkamagaluru: Google Ads, Facebook and Instagram (Meta) ads aimed at people near you, with a monthly report of calls, messages and leads.",
        h1=("Google & Meta ads", "that bring calls and leads"), kn="ಗೂಗಲ್, ಫೇಸ್‌ಬುಕ್ ಮತ್ತು ಇನ್‌ಸ್ಟಾಗ್ರಾಮ್ ಜಾಹೀರಾತುಗಳು",
        lead="Ads on Google Search, Google Maps, YouTube, Facebook and Instagram, aimed at the people in your area who are ready to buy, with a monthly report of what they brought in.",
        about=[
            "Paid ads are the fastest way to get in front of customers. The hard part is spending the budget on the right people and not on clicks that never call.",
            "Sahyora plans and runs Google Ads and Meta (Facebook and Instagram) ads for businesses in Chikkamagaluru and across Karnataka. We choose the areas, searches and audiences, write the ads, design the creatives, send the clicks to a page or WhatsApp chat that converts, and track calls, messages and form leads so you can see what you get for your budget.",
        ],
        included=[
            ("Google Search ads", "Show up at the top when people search for what you sell, near you."),
            ("Google Maps and local ads", "Bring calls and direction requests straight to your shop or office."),
            ("Facebook and Instagram ads", "Reach people by place, age and interest, with click-to-WhatsApp and lead forms."),
            ("YouTube ads", "Short videos for awareness and remarketing."),
            ("Ad creatives and copy", "Images, short videos and text written for each platform."),
            ("Tracking and monthly reports", "Calls, messages and leads measured, with clear advice on what to change."),
        ],
        for_whom=["Homestays and resorts in season", "Real estate, layouts and builders", "Clinics and hospitals", "Schools and admissions",
                  "Shops, showrooms and new launches", "Events and offers"],
        faqs=[
            ("How much should I spend on ads?", "It depends on your area, your competition and your goal. We suggest a starting budget after the first call, start small, and grow the spend only on what brings enquiries."),
            ("Is the ad budget included in your fee?", "No. The ad budget is paid directly to Google or Meta from your account. Our fee covers planning, creatives, management and reporting."),
            ("Can ads send people straight to WhatsApp?", "Yes. Click-to-WhatsApp ads open a chat with your business, which works very well for local enquiries."),
        ],
        related=["social-media-marketing-chikkamagaluru", "seo-services-chikkamagaluru", "photo-video-editing-chikkamagaluru"],
        wa="Hello Sahyora team, I'd like to run Google or Instagram ads for my business. Can we talk?",
    ),
    dict(
        slug="social-media-marketing-chikkamagaluru", group="digital", short="Social media marketing",
        title="Social Media Marketing & Management in Chikkamagaluru | Instagram & Facebook | Sahyora",
        desc="Social media marketing in Chikkamagaluru: Instagram and Facebook posts, reels, stories, replies and brand collaborations with local creators, planned and published for you every month.",
        h1=("Social media marketing", "in Chikkamagaluru"), kn="ಸೋಶಿಯಲ್ ಮೀಡಿಯಾ ನಿರ್ವಹಣೆ",
        lead="Posts, reels, stories and replies on Instagram and Facebook, planned and published for you every month, plus collaborations with local creators and brands.",
        about=[
            "Customers check your Instagram or Facebook before they call. An active, good-looking page builds trust. An empty one makes people wonder if you are still open.",
            "Sahyora handles social media for homestays, cafés, shops, clinics, schools and builders in Chikkamagaluru and across Karnataka. We plan a monthly calendar, design the posts, edit reels, write captions in English or Kannada, publish on time and reply to comments and messages. We also arrange brand collaborations with local creators and businesses that suit you.",
        ],
        included=[
            ("Monthly content calendar", "A plan of posts, reels and stories you approve before anything goes out."),
            ("Post and reel design", "Graphics, short videos and captions in your brand style."),
            ("Publishing and replies", "Posted on time, with comments and messages answered or passed to you."),
            ("Brand collaborations", "Partnerships with local creators, influencers and brands that fit your business."),
            ("Profile setup and clean-up", "Bio, highlights, links and WhatsApp buttons set up properly."),
            ("Monthly report", "Reach, followers, messages and the posts that worked best."),
        ],
        for_whom=["Homestays, resorts and cafés", "Shops, boutiques and showrooms", "Clinics, gyms and salons", "Schools and coaching centres", "Builders and interior designers"],
        faqs=[
            ("Which platforms do you manage?", "Mainly Instagram and Facebook, and YouTube where it makes sense. We can also share posts to your WhatsApp Business status and catalogue."),
            ("Do I need to send you photos?", "It helps. We can work with your phone photos, our edits, or a shoot at your place. See our photo and video editing service."),
            ("Can you post in Kannada?", "Yes. We write captions and creatives in English, Kannada or both."),
        ],
        related=["google-meta-ads-chikkamagaluru", "photo-video-editing-chikkamagaluru", "logo-design-branding-chikkamagaluru"],
        wa="Hello Sahyora team, I'd like help with my Instagram and Facebook. Can we talk?",
    ),
    dict(
        slug="google-business-profile-whatsapp-business", group="digital", short="Google & WhatsApp Business",
        title="Google Business Profile & WhatsApp Business Setup in Chikkamagaluru | Sahyora",
        desc="Google Business Profile (Google My Business) setup and optimisation, Google Maps listing, reviews, and WhatsApp Business catalogue setup for businesses in Chikkamagaluru.",
        h1=("Google Business Profile", "and WhatsApp Business setup"), kn="ಗೂಗಲ್ ಬಿಸಿನೆಸ್ ಪ್ರೊಫೈಲ್ ಮತ್ತು ವಾಟ್ಸ್‌ಆ್ಯಪ್ ಬಿಸಿನೆಸ್",
        lead="Get on Google Maps with a complete, verified profile, collect genuine reviews, and set up a proper WhatsApp Business account with a catalogue and quick replies.",
        about=[
            "For local searches, your Google Business Profile (earlier called Google My Business) is often seen before your website. It shows your location, hours, photos, reviews and a call button right on Google Search and Maps.",
            "Sahyora creates or claims your profile, helps with verification, picks the right categories, adds photos, services and posts, and sets up a simple way to collect reviews. We also set up WhatsApp Business with your catalogue, business hours, greeting and quick replies, so enquiries from Google turn into conversations.",
        ],
        included=[
            ("Profile creation or claiming", "New listing or taking control of an existing one, with help through verification."),
            ("Profile optimisation", "Categories, services, description, hours, photos and booking or WhatsApp links."),
            ("Google Maps location", "Your pin in the right place so directions work."),
            ("Reviews", "A review link and QR code, and help replying to reviews."),
            ("WhatsApp Business setup", "Business profile, catalogue, greeting, away message, labels and quick replies."),
            ("Posts and updates", "Offers and updates posted to your Google profile every month, if you want it."),
        ],
        for_whom=["Shops and showrooms", "Homestays and resorts", "Clinics and labs", "Restaurants and cafés", "Builders, contractors and machinery owners"],
        faqs=[
            ("Is a Google Business Profile free?", "Yes, Google does not charge for the profile. Our fee covers the setup, optimisation and monthly upkeep."),
            ("My business already shows on Google Maps but I don't control it. Can you help?", "Yes. We help you claim the existing listing, or request ownership if someone else manages it."),
            ("Can customers order from my WhatsApp catalogue?", "Yes. Customers can browse your catalogue and send you an order or enquiry in the chat."),
        ],
        related=["seo-services-chikkamagaluru", "website-development-chikkamagaluru", "social-media-marketing-chikkamagaluru"],
        wa="Hello Sahyora team, I'd like help setting up my Google Business Profile and WhatsApp Business.",
    ),
    dict(
        slug="logo-design-branding-chikkamagaluru", group="digital", short="Logo & branding",
        title="Logo Design & Branding in Chikkamagaluru | Visiting Cards, Flex & Brand Kits | Sahyora",
        desc="Logo design and branding in Chikkamagaluru: logo, colours, fonts, visiting cards, letterheads, flex boards, signage and social media kits that look like one brand.",
        h1=("Logo design & branding", "in Chikkamagaluru"), kn="ಲೋಗೋ ವಿನ್ಯಾಸ ಮತ್ತು ಬ್ರ್ಯಾಂಡಿಂಗ್",
        lead="A logo, colours and a set of designs that make your business look like one brand, from the visiting card to the flex board to the Instagram page.",
        about=[
            "People remember a business by how it looks. A clear logo and consistent colours make you look established and trustworthy, and make every ad and post work harder.",
            "Sahyora designs logos and brand kits for new and growing businesses in Chikkamagaluru and across Karnataka. We start by understanding your business and customers, show you logo directions, refine the one you like, and then apply it to everything you need, in English, Kannada or both.",
        ],
        included=[
            ("Logo design", "A few directions to choose from, refined into a final logo in every format you need."),
            ("Brand kit", "Colours, fonts and simple rules so everything you make looks consistent."),
            ("Visiting cards and stationery", "Cards, letterheads, invoices and envelopes ready to print."),
            ("Flex boards and signage", "Shop boards, site boards, banners and standees."),
            ("Social media kit", "Profile pictures, cover images and post templates."),
            ("Packaging and labels", "Labels for coffee, spices, produce and products."),
        ],
        for_whom=["New businesses and start-ups", "Shops and showrooms", "Homestays and cafés", "Coffee and produce brands", "Builders and contractors"],
        faqs=[
            ("What files will I get?", "Print-ready and web-ready files of your logo (including PNG, SVG and PDF), plus the brand colours and fonts."),
            ("Can you redesign my existing logo?", "Yes. We can refresh an existing logo while keeping what your customers already recognise."),
            ("Do you also print?", "We prepare print-ready files and can coordinate with local printers for cards, flex and signage."),
        ],
        related=["social-media-marketing-chikkamagaluru", "website-development-chikkamagaluru", "photo-video-editing-chikkamagaluru"],
        wa="Hello Sahyora team, I need a logo and branding for my business.",
    ),
    dict(
        slug="photo-video-editing-chikkamagaluru", group="digital", short="Photo & video editing",
        title="Photo & Video Editing in Chikkamagaluru | Reels, Promo Videos & Walkthroughs | Sahyora",
        desc="Photo and video editing in Chikkamagaluru: product photos, Instagram reels, promo videos, homestay and property walkthroughs, and 3D project videos for businesses.",
        h1=("Photo & video editing", "that stops the scroll"), kn="ಫೋಟೋ ಮತ್ತು ವಿಡಿಯೋ ಎಡಿಟಿಂಗ್",
        lead="Product shots, reels, promo videos and walkthroughs, edited for Instagram, YouTube, ads and your website.",
        about=[
            "Good photos and short videos are what make people stop scrolling, open your profile and send a message. Most businesses already have the footage on their phones. It just needs editing.",
            "Sahyora edits photos and videos for homestays, cafés, shops, coffee estates, builders and events in Chikkamagaluru and across Karnataka. We clean up and colour-correct photos, cut reels with music and text, and make promo videos and property walkthroughs sized for every platform.",
        ],
        included=[
            ("Product and food photos", "Clean, bright, colour-corrected photos for your website, menu and catalogue."),
            ("Instagram reels and shorts", "Short vertical videos with music, captions and text."),
            ("Promo and ad videos", "Short videos made for Google, YouTube, Facebook and Instagram ads."),
            ("Homestay and property walkthroughs", "Room, estate and site tours that help guests and buyers decide."),
            ("Construction and 3D project videos", "Before-and-after, progress and 3D elevation videos for builders."),
            ("Event highlights", "Openings, launches and celebrations, edited into short highlight videos."),
        ],
        for_whom=["Homestays, resorts and cafés", "Shops and product brands", "Coffee estates", "Builders, architects and interior designers", "Events and launches"],
        faqs=[
            ("Can I send you videos shot on my phone?", "Yes. Most of our edits start from phone footage. We will tell you how to shoot so the edit looks its best."),
            ("Do you shoot as well?", "Ask us. We can plan a shoot at your place in and around Chikkamagaluru."),
            ("Which sizes do you deliver?", "Vertical for reels and stories, square for posts and horizontal for YouTube and your website."),
        ],
        related=["social-media-marketing-chikkamagaluru", "google-meta-ads-chikkamagaluru", "logo-design-branding-chikkamagaluru"],
        wa="Hello Sahyora team, I need photo or video editing for my business.",
    ),
    dict(
        slug="website-hosting-maintenance", group="digital", short="Hosting & website care",
        title="Website Hosting, Domain & Maintenance in Chikkamagaluru | Sahyora",
        desc="Domain registration, website hosting, SSL, backups, updates and small edits for businesses in Chikkamagaluru, so your website stays fast, safe and online.",
        h1=("Website hosting", "and website care"), kn="ವೆಬ್‌ಸೈಟ್ ಹೋಸ್ಟಿಂಗ್ ಮತ್ತು ನಿರ್ವಹಣೆ",
        lead="Domain, hosting, security, backups, updates and small edits, handled for you every month so your site stays fast, safe and online.",
        about=[
            "A website needs looking after. Domains expire, software needs updates, and forms break when nobody is watching. A site that goes down or loads slowly loses customers and slips on Google.",
            "Sahyora registers and renews domains, hosts websites, sets up SSL (the padlock), business email and backups, and makes small text, photo and price changes when you need them. You get one number to call when something on your website needs changing.",
        ],
        included=[
            ("Domain registration and renewal", ".com, .in and other domains, renewed before they expire."),
            ("Hosting and SSL", "Fast, secure hosting with the padlock (HTTPS) set up."),
            ("Business email", "Email at your own domain, set up on your phone."),
            ("Backups and security", "Regular backups and updates to keep the site safe."),
            ("Small edits", "Text, photo, price and offer changes when you ask."),
            ("Speed and uptime checks", "We keep an eye on speed and fix problems before customers notice."),
        ],
        for_whom=["Businesses with an existing website", "New websites built by Sahyora", "Sites that are slow, broken or out of date"],
        faqs=[
            ("Can you take over a website someone else built?", "Yes. We review it first, then move or manage it as needed."),
            ("Will I own my domain?", "Yes. The domain is registered in your business's name."),
            ("What if I need a bigger change?", "Small edits are covered. For new pages or features we give you a separate price before we start."),
        ],
        related=["website-development-chikkamagaluru", "seo-services-chikkamagaluru", "app-development-chikkamagaluru"],
        wa="Hello Sahyora team, I need help with hosting or maintaining my website.",
    ),
    # ------------------------------ CIVIL ------------------------------
    dict(
        slug="building-plan-chikkamagaluru", group="civil", short="Building planning",
        title="Building Plan & House Plan in Chikmagalur (Chikkamagaluru) | Sahyora",
        desc="Building planning in Chikmagalur: 2D house plans, floor plans, site plans, total station survey, soil testing and estimates for construction and bank loans, for houses, villas and commercial buildings.",
        h1=("Building planning & house plans", "in Chikmagalur"), kn="ಚಿಕ್ಕಮಗಳೂರಿನಲ್ಲಿ ಮನೆ ನಕ್ಷೆ ಮತ್ತು ಕಟ್ಟಡ ಯೋಜನೆ",
        lead="2D house plans, floor plans and site plans, with survey, soil testing and estimates for construction and bank loans, so you know the layout and the cost before work starts.",
        about=[
            "A good plan saves money on site. It fixes the layout, room sizes and structure on paper, where changes are cheap, and gives you a clear estimate to compare quotes and apply for a home loan.",
            "Sahyora prepares building plans for houses, villas, homestays, shops and commercial buildings in Chikmagalur (Chikkamagaluru) and nearby towns. We start with a site visit and total station survey, design the layout around your needs, your plot and its slope, and give you drawings and an estimate you can take to the bank.",
            "Planning, 3D elevation, structural design and construction are all done by one team, so the plan you approve is the building we deliver.",
        ],
        included=[
            ("2D house plans and floor plans", "Floor plans, sections and elevations for houses and villas."),
            ("Site plans", "Plot layout, setbacks, parking, access and drainage."),
            ("Commercial building plans", "Shops, complexes, offices, homestays and resorts."),
            ("Total station survey", "Accurate land and contour survey of your site."),
            ("Soil testing", "Soil tests to choose the right foundation."),
            ("Estimates for building and bank loans", "Detailed cost estimates for planning and home loan applications."),
            ("Extensions and first-floor plans", "Plans for adding rooms or floors to an existing building."),
        ],
        for_whom=["New houses and villas", "Homestays and resorts", "Shops and commercial buildings", "House extensions and first-floor additions", "Coffee estate buildings", "NRIs planning a home in Chikmagalur"],
        faqs=[
            ("Do you prepare estimates for home loans?", "Yes. We prepare building estimates in the format banks usually ask for."),
            ("Can you plan a house on a sloping or estate plot?", "Yes. We survey the site first and plan the layout around the slope, access and drainage."),
            ("Do you only make plans, or also build?", "Both. You can take the plans to any contractor, or we can build it for you. See our construction service."),
        ],
        related=["3d-elevation-design-chikkamagaluru", "structural-design-chikkamagaluru", "construction-company-chikkamagaluru"],
        wa="Hello Sahyora team, I need a building plan for my site. Can we talk?",
    ),
    dict(
        slug="3d-elevation-design-chikkamagaluru", group="civil", short="3D elevation",
        title="3D Elevation Design in Chikmagalur (Chikkamagaluru) | Sahyora",
        desc="3D elevation design in Chikmagalur: front elevation, exterior and interior 3D views and walkthroughs for houses, villas, homestays and commercial buildings, before you build.",
        h1=("3D elevation design", "in Chikmagalur"), kn="ಚಿಕ್ಕಮಗಳೂರಿನಲ್ಲಿ 3D ಎಲಿವೇಶನ್ ವಿನ್ಯಾಸ",
        lead="See your house or building in realistic 3D before construction: front elevation, colours, materials and interiors, changed until you're happy.",
        about=[
            "A 2D plan shows the layout. A 3D elevation shows what your building will actually look like from the road: the shape, the roof, the colours, the stone and wood, the windows and the lighting.",
            "Sahyora designs 3D front elevations and interior views for houses, villas, homestays, shops and commercial buildings in Chikmagalur (Chikkamagaluru) and nearby towns. We work from your plan, or prepare the plan too, try different looks with you, and finalise one design that the construction team then builds.",
        ],
        included=[
            ("Front elevation design", "Modern, traditional, Malnad-style or contemporary designs for your building's front."),
            ("Full exterior 3D views", "All sides of the building, with colours, materials and landscaping."),
            ("Interior 3D views", "Living, kitchen and bedroom views to plan the interiors."),
            ("3D walkthrough videos", "A short video tour of the building before it's built."),
            ("Colour and material options", "Compare paint colours, cladding, stone, tiles and wood."),
            ("Commercial and homestay elevations", "Shop fronts, complexes, resorts and homestays that stand out."),
        ],
        for_whom=["Families building a new house", "Villa and homestay owners", "Shop and commercial building owners", "Renovation and front-elevation makeovers", "Builders who need 3D views for clients"],
        faqs=[
            ("Can I see my house in 3D before building?", "Yes. That is exactly what a 3D elevation is for. You can ask for changes before construction starts, when they cost nothing on site."),
            ("Can you design an elevation for my existing plan?", "Yes. Send us your plan and we will design the 3D elevation for it."),
            ("Can I get a walkthrough video?", "Yes. We can make a short 3D walkthrough video of the exterior and interiors."),
        ],
        related=["building-plan-chikkamagaluru", "structural-design-chikkamagaluru", "interior-design-chikkamagaluru"],
        wa="Hello Sahyora team, I'd like a 3D elevation for my house. Can we talk?",
    ),
    dict(
        slug="structural-design-chikkamagaluru", group="civil", short="Structural design",
        title="Structural Design & Structural Engineering in Chikmagalur | Sahyora",
        desc="Structural design in Chikmagalur (Chikkamagaluru): foundation, column, beam and slab design, RCC structural drawings and soil-based foundation design for houses and commercial buildings.",
        h1=("Structural design", "in Chikmagalur"), kn="ಚಿಕ್ಕಮಗಳೂರಿನಲ್ಲಿ ಕಟ್ಟಡದ ಸ್ಟ್ರಕ್ಚರಲ್ ವಿನ್ಯಾಸ",
        lead="Foundations, columns, beams and slabs designed for your soil, your site and your building, with clear RCC drawings for the site team.",
        about=[
            "Structural design decides whether a building stays safe and crack-free for decades. In the Malnad region, with sloping plots, heavy monsoon rain and soil that changes from site to site, it matters even more.",
            "Sahyora prepares structural designs and RCC drawings for houses, villas, homestays and commercial buildings in Chikmagalur (Chikkamagaluru) and nearby towns. We start from the soil test and the architectural plan, design the foundation and frame, and give the site team clear drawings with sizes and reinforcement details.",
        ],
        included=[
            ("Foundation design", "Footings and foundations chosen from the soil test and site conditions."),
            ("Column, beam and slab design", "The RCC frame sized for the loads of your building."),
            ("RCC structural drawings", "Clear drawings with sizes and reinforcement details for the site."),
            ("Soil testing", "Soil tests to choose the right foundation."),
            ("Retaining walls and slopes", "Walls for sloping plots and cut-and-fill sites."),
            ("First-floor and extension checks", "Checking whether an existing building can take another floor."),
        ],
        for_whom=["New houses and villas", "Commercial buildings and complexes", "Homestays and resorts", "Buildings on sloping plots", "Owners adding a floor to an existing house"],
        faqs=[
            ("Why do I need structural design for a house?", "It makes sure the foundation, columns, beams and slabs are the right size for your soil and your building, so the house is safe and you don't waste money on extra steel and concrete."),
            ("Can you check if I can add a floor to my house?", "Yes. We look at the existing structure and tell you what is possible and what strengthening it needs."),
            ("Do you supervise construction to the design?", "Yes. Our site supervision checks that the work on site follows the structural drawings."),
        ],
        related=["building-plan-chikkamagaluru", "construction-company-chikkamagaluru", "3d-elevation-design-chikkamagaluru"],
        wa="Hello Sahyora team, I need structural design for a building. Can we talk?",
    ),
    dict(
        slug="construction-company-chikkamagaluru", group="civil", short="Construction",
        title="Construction Company in Chikmagalur | Building Contractors | Sahyora",
        desc="Construction company and building contractors in Chikkamagaluru (Chikmagalur): houses, villas, homestays and commercial buildings, foundation and RCC, masonry, compound walls, renovation and site supervision.",
        h1=("Construction company", "in Chikmagalur"), kn="ಚಿಕ್ಕಮಗಳೂರಿನಲ್ಲಿ ಮನೆ ಮತ್ತು ಕಟ್ಟಡ ನಿರ್ಮಾಣ",
        lead="Houses, villas, homestays and commercial buildings, from foundation to finishing, with our own team, our own machinery and regular updates.",
        about=[
            "Building in the Malnad region brings its own challenges: hilly sites, heavy monsoons, soft soil in places and difficult access. You need a builder who knows the ground and can bring the right machines.",
            "Sahyora is a construction company based in Dantaramakki, Chikkamagaluru. We build houses, villas, homestays and commercial buildings, and handle everything from earthwork and foundations to RCC, masonry, plumbing, electrical and finishing. Because we also do planning, interiors and machinery rental, one team can take your project from drawing to handover.",
        ],
        included=[
            ("Houses and villas", "New homes built to your plan, from foundation to finishing."),
            ("Commercial buildings", "Shops, offices, complexes, homestays and resorts."),
            ("Foundation and RCC work", "Footings, columns, beams and slabs."),
            ("Masonry and plastering", "Block and brick work, plastering and finishing."),
            ("Compound walls and gates", "Boundary walls, retaining walls and gates."),
            ("Drains, culverts and water tanks", "Drainage, culverts, sumps and overhead tanks."),
            ("Renovation and repairs", "Extensions, repairs, waterproofing and upgrades."),
            ("Plumbing and electrical", "Complete plumbing and electrical work."),
            ("Site supervision", "Supervision and quality checks for your project."),
        ],
        for_whom=["Families building a new home", "Homestay and resort owners", "Coffee estate owners", "Shop and commercial building owners", "NRIs building back home"],
        faqs=[
            ("Do you take full house construction contracts?", "Yes. We can build your house from foundation to finishing, or take up specific work like RCC, masonry or compound walls."),
            ("Can you build on hilly or estate land?", "Yes. We work on hilly and estate sites around Chikkamagaluru, and use our own excavators and JCB for site preparation."),
            ("Will I get updates during construction?", "Yes. We share regular progress updates and photos, and you can visit the site any time."),
        ],
        related=["building-plan-chikkamagaluru", "3d-elevation-design-chikkamagaluru", "interior-design-chikkamagaluru", "jcb-excavator-rental-earthwork-chikkamagaluru"],
        wa="Hello Sahyora team, I'm planning a construction project. Can we talk?",
    ),
    dict(
        slug="interior-design-chikkamagaluru", group="civil", short="Interior design",
        title="Interior Designers in Chikkamagaluru | Modular Kitchen, Wardrobes & False Ceiling | Sahyora",
        desc="Interior design and execution in Chikkamagaluru: modular kitchens, wardrobes, false ceilings and lighting, flooring, painting, woodwork, furniture, and shop and office interiors.",
        h1=("Interior design", "in Chikkamagaluru"), kn="ಒಳಾಂಗಣ ವಿನ್ಯಾಸ",
        lead="Modular kitchens, wardrobes, false ceilings, flooring and furniture for homes, homestays, shops and offices, designed in 3D and built by our team.",
        about=[
            "Interiors are what you live with every day. Planning them in 3D first means fewer surprises, better use of space and a clear cost before work starts.",
            "Sahyora designs and executes interiors for homes, homestays, resorts, shops and offices in Chikkamagaluru and nearby towns. We measure your space, show you the design in 3D, agree the materials and finishes, and build it with our own team, coordinating carpenters, electricians, painters and tilers so you deal with one team.",
        ],
        included=[
            ("Modular kitchen", "Kitchens designed for how you cook, with durable finishes."),
            ("Wardrobes and storage", "Wardrobes, lofts, TV units and storage that fit your rooms."),
            ("False ceilings and lighting", "Gypsum and other false ceilings with planned lighting."),
            ("Flooring and tiles", "Tiles, granite, wooden and vinyl flooring."),
            ("Painting and wall finishes", "Interior and exterior painting, textures and wall finishes."),
            ("Doors, windows and woodwork", "Main doors, windows, frames and custom woodwork."),
            ("Furniture", "Beds, dining, seating and custom furniture."),
            ("Shop and office interiors", "Showrooms, shops, clinics and offices."),
        ],
        for_whom=["New homes and flats", "Homestays and resorts", "Shops and showrooms", "Clinics and offices", "Home renovations"],
        faqs=[
            ("Do you show the design before starting work?", "Yes. We prepare 3D views of the main rooms so you can agree the look, layout and materials before work starts."),
            ("Can you do only a modular kitchen or wardrobes?", "Yes. You can choose a single room or item, or the full home."),
            ("Do you also do interiors for homestays and shops?", "Yes. We design and build interiors for homestays, resorts, shops, showrooms and offices."),
        ],
        related=["construction-company-chikkamagaluru", "building-plan-chikkamagaluru", "3d-elevation-design-chikkamagaluru", "photo-video-editing-chikkamagaluru"],
        wa="Hello Sahyora team, I'm interested in interior design. Can we talk?",
    ),
    dict(
        slug="jcb-excavator-rental-earthwork-chikkamagaluru", group="civil", short="Earthwork & JCB rental",
        title="JCB & Excavator Rental, Earthwork in Chikkamagaluru | EX 70–EX 210, Tippers | Sahyora",
        desc="JCB and excavator on hire in Chikkamagaluru with operators: EX 70, EX 110, EX 200, EX 210, tippers and AJAX mixer. Earthwork, irrigation ponds, lake construction, jungle cleaning, layouts and roads.",
        h1=("JCB & excavator rental", "and earthwork in Chikkamagaluru"), kn="ಜೆಸಿಬಿ ಮತ್ತು ಹಿಟಾಚಿ ಬಾಡಿಗೆ, ಮಣ್ಣಿನ ಕೆಲಸ",
        lead="Our own excavators, JCB, tippers and concrete mixer, with operators, for earthwork, irrigation ponds, lake works, estate clearing, layouts and roads.",
        about=[
            "Earthwork in and around coffee country needs the right machine for the slope, the soil and the access road, and operators who know the area.",
            "Sahyora owns and runs its own machinery from Chikkamagaluru: EX 70, EX 110, EX 200 and EX 210 excavators (often called Hitachi), a JCB, tippers and an AJAX 2000 self-loading concrete mixer. You can hire a machine with an operator, or give us the whole job: irrigation ponds, lake construction and restoration, jungle cleaning, layouts, concrete roads, retaining walls and concrete drying yards (kana) for coffee estates.",
        ],
        included=[
            ("Excavator rental", "EX 70, EX 110, EX 200 and EX 210 excavators with operators."),
            ("JCB rental", "JCB backhoe loader for digging, loading and levelling."),
            ("Tipper rental", "Tippers for moving soil, stone and materials."),
            ("AJAX 2000 mixer", "Self-loading concrete mixer for on-site concrete."),
            ("Irrigation ponds", "New ponds and farm ponds for estates and farms."),
            ("Lake construction and restoration", "New lakes, desilting and restoration of old lakes and tanks."),
            ("Jungle cleaning", "Clearing land and estates for planting or construction."),
            ("Layout works and concrete roads", "Site layouts, levelling, estate roads and concrete roads."),
            ("Retaining walls and concrete kana", "Retaining walls for slopes and concrete drying yards for coffee."),
        ],
        for_whom=["Coffee and arecanut estate owners", "Farmers and plantation owners", "Builders and contractors", "Layout and land developers", "Gram panchayat and community works"],
        faqs=[
            ("Do you rent machines with an operator?", "Yes. All our machines come with an experienced operator."),
            ("Do you rent by the hour or by the day?", "Both are possible depending on the machine and the job. Call or WhatsApp us with the work and location for the rate."),
            ("Can you take up a full pond or lake project?", "Yes. We can plan and carry out the full job: survey, digging, bunds and finishing."),
        ],
        related=["construction-company-chikkamagaluru", "building-plan-chikkamagaluru", "3d-elevation-design-chikkamagaluru"],
        wa="Hello Sahyora team, I need a JCB / excavator for some work. Can you share availability and rates?",
    ),
    dict(
        slug="labour-supply-chikkamagaluru", group="civil", short="Labour supply",
        title="Labour Supply in Chikmagalur (Chikkamagaluru) | Sahyora",
        desc="Labour supply in Chikmagalur for any kind of work: masons, helpers, carpenters, painters, electricians, loading, cleaning and coffee estate labour.",
        h1=("Labour supply", "in Chikmagalur"), kn="ಎಲ್ಲಾ ರೀತಿಯ ಕೆಲಸಗಳಿಗೆ ಕಾರ್ಮಿಕರು",
        lead="Skilled and general workers for any kind of work: building sites, homes, shops, farms and coffee estates in and around Chikkamagaluru.",
        about=[
            "Not having the right people at the right time can hold up a whole job. Tell us what work you have, and we'll arrange the labour for it.",
            "Sahyora supplies labour in and around Chikkamagaluru (Chikmagalur), from masons, carpenters and painters to helpers, loading workers and coffee estate labour. If the work you need isn't listed here, ask us.",
        ],
        included=[
            ("Masons and helpers", "For brick and block work, plastering, concreting and general site work."),
            ("Centring and bar bending workers", "Shuttering, centring and steel work for slabs, beams and columns."),
            ("Carpenters", "Doors, windows, furniture and general woodwork."),
            ("Painters", "Interior and exterior painting."),
            ("Tile and flooring workers", "Tile, granite and flooring work."),
            ("Plumbers and electricians", "Plumbing and electrical work for new buildings and repairs."),
            ("Welders", "Gates, grills, roofing and fabrication work."),
            ("Loading and unloading", "Moving building materials, goods and household items."),
            ("Coffee estate and farm labour", "Picking, weeding, planting and other estate and farm work."),
            ("Cleaning labour", "Site, house and compound cleaning."),
            ("Any other labour", "Need something else? Tell us the work and we'll let you know."),
        ],
        for_whom=["Home owners", "Builders and contractors", "Coffee and arecanut estate owners", "Farmers", "Shops, godowns and offices", "Homestays and resorts"],
        steps=LABOUR_STEPS,
        faqs=[
            ("What kind of labour do you supply?", "Any kind: masons, helpers, carpenters, painters, tile workers, plumbers, electricians, welders, loading workers, estate and farm workers, and cleaners. If you need something else, ask us."),
            ("How do I ask for labour?", "Call or WhatsApp us with the type of work, the number of people, the place and the dates. We'll confirm availability and the rate."),
            ("What does it cost?", "It depends on the type of work, the number of people, the number of days and the location. We tell you the rate before work starts."),
        ],
        related=["construction-company-chikkamagaluru", "jcb-excavator-rental-earthwork-chikkamagaluru", "interior-design-chikkamagaluru"],
        wa="Hello Sahyora team, I need labour for some work. Can you share availability and rates?",
    ),
]

BY_SLUG = {s["slug"]: s for s in SERVICES}
GROUPS = {"digital": "Digital services", "civil": "Civil works"}


def e(text):
    return html.escape(text, quote=True)


def head(prefix, title, desc, url, schema):
    return f"""<!doctype html>
<html lang="en-IN" data-theme="mustard">
<head>
  <!-- Google tag (gtag.js) - Google Analytics G-H5VX80HPK3 -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-H5VX80HPK3"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-H5VX80HPK3');
  </script>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#0b2e23">
  <meta name="geo.region" content="IN-KA">
  <meta name="geo.placename" content="Chikkamagaluru">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{prefix}assets/img/sahyora-logo.jpg">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_IN">
  <meta property="og:site_name" content="Sahyora">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{LOGO}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="800">
  <meta property="og:image:alt" content="Sahyora Digital &amp; Construction logo">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(desc)}">
  <meta name="twitter:image" content="{LOGO}">
  <script src="{prefix}js/analytics.js"></script>
  <link rel="preconnect" href="https://www.googletagmanager.com">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&family=Noto+Sans+Kannada:wght@500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}css/style.css">
  <link rel="stylesheet" href="{prefix}css/page.css">
  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>
</head>
<body>
  <svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <symbol id="logo" viewBox="0 0 120 80">
      <path d="M2 64 L60 10 L118 62 L104 62 L60 24 L16 64 Z" fill="var(--logo-roof)"/>
      <path d="M79 22 h10 v24 l-10 -9 Z" fill="var(--logo-roof)"/>
      <g fill="var(--logo-roof)"><rect x="52" y="31" width="7" height="7"/><rect x="61" y="31" width="7" height="7"/><rect x="52" y="40" width="7" height="7"/><rect x="61" y="40" width="7" height="7"/></g>
      <path d="M22 66 C44 52 80 48 106 60 C80 54 50 56 28 68 Z" fill="var(--logo-swoosh)"/>
    </symbol>
  </svg>
  <a class="skip" href="#main">Skip to content</a>
  <header class="nav">
    <a class="brand" href="{prefix}" aria-label="Sahyora home">
      <svg class="brand-mark" viewBox="0 0 120 80" aria-hidden="true"><use href="#logo"/></svg>
      <span class="brand-text"><strong>SAHYORA</strong><small>Digital · Construction · Beyond</small></span>
    </a>
    <nav class="nav-links" aria-label="Main">
      <a href="{prefix}">Home</a>
      <a href="{prefix}services/#digital">Digital</a>
      <a href="{prefix}services/#civil">Civil works</a>
      <a href="{prefix}#packages">Packages</a>
      <a href="{prefix}#contact">Contact</a>
    </nav>
    <a class="enquiry-btn" href="#" data-wa="Hello Sahyora team, I visited your website and have an enquiry.">WhatsApp us</a>
    <button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
  </header>
"""


def footer(prefix):
    dig = "".join(f'<a href="{prefix}services/{s["slug"]}/">{e(s["short"])}</a>' for s in SERVICES if s["group"] == "digital")
    civ = "".join(f'<a href="{prefix}services/{s["slug"]}/">{e(s["short"])}</a>' for s in SERVICES if s["group"] == "civil")
    return f"""  <footer class="footer">
    <div class="ft-top">
      <div class="ft-brand">
        <svg viewBox="0 0 120 80" aria-hidden="true"><use href="#logo"/></svg>
        <div><strong>SAHYORA</strong><span>A Foundation for Possibilities.</span></div>
      </div>
      <nav class="ft-cols" aria-label="Footer">
        <div><h4>Digital</h4>{dig}</div>
        <div><h4>Civil</h4>{civ}<a href="{prefix}services/">All services</a></div>
        <div><h4>Contact</h4><a href="tel:+918867827244">+91 88678 27244</a><a href="tel:+917892494778">+91 78924 94778</a><a href="tel:+919481152277">+91 94811 52277</a><a href="mailto:info@sahyoraworks.com">info@sahyoraworks.com</a><a href="https://www.google.com/maps/search/?api=1&amp;query=Stadium+Road+Near+Sarathi+Coffee+Curing+Dantaramakki+Chikkamagaluru+577102" target="_blank" rel="noopener">Stadium Road, Dantaramakki, Chikkamagaluru 577102</a><a href="https://www.linkedin.com/company/sahyora-digital-construction/" target="_blank" rel="noopener">LinkedIn</a><a href="https://www.instagram.com/sahyora_works/" target="_blank" rel="noopener">Instagram @sahyora_works</a></div>
      </nav>
    </div>
    <div class="ft-bottom">
      <span>© <span data-year>{datetime.date.today().year}</span> Sahyora Digital &amp; Construction · Dantaramakki, Chikkamagaluru, Karnataka 577102</span>
      <span class="ft-privacy">We use Google Analytics to count visits and see which pages help. It doesn't collect your name, phone number or messages.</span>
    </div>
  </footer>
  <a class="fab fab-wa" href="#" data-wa="Hi Sahyora, I have an enquiry." aria-label="Chat on WhatsApp">
    <svg viewBox="0 0 32 32" width="26" height="26" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3Zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6Zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.4Z"/></svg>
  </a>
  <script src="{prefix}js/page.js" defer></script>
</body>
</html>
"""


PROVIDER = {
    "@type": ["ProfessionalService", "HomeAndConstructionBusiness"],
    "@id": SITE + "#business",
    "name": "Sahyora Digital & Construction",
    "url": SITE,
    "telephone": "+91-88678-27244",
    "image": LOGO,
    "address": {"@type": "PostalAddress", "streetAddress": "Stadium Road, Near Sarathi Coffee Curing, Dantaramakki",
                "addressLocality": "Chikkamagaluru", "addressRegion": "Karnataka", "postalCode": "577102", "addressCountry": "IN"},
}


def area_schema(areas):
    out = []
    for a in areas:
        if a.startswith(("Anywhere", "Online", "Other")):
            continue
        out.append({"@type": "City", "name": a.replace(" town", "").replace("N.R. Pura", "Narasimharajapura")})
    out.append({"@type": "State", "name": "Karnataka"})
    return out


def crumbs_schema(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def service_page(s):
    prefix = "../../"
    url = f"{SITE}services/{s['slug']}/"
    civil = s["group"] == "civil"
    areas = CIVIL_AREAS if civil else DIGITAL_AREAS
    steps = s.get("steps") or (CIVIL_STEPS if civil else DIGITAL_STEPS)
    group_name = GROUPS[s["group"]]
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": s["short"] + " in Chikkamagaluru", "serviceType": s["short"],
         "description": s["desc"], "url": url, "provider": PROVIDER, "areaServed": area_schema(areas),
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": s["short"], "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": t}} for t, _ in s["included"]]}},
        crumbs_schema([("Home", SITE), ("Services", SITE + "services/"), (s["short"], url)]),
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]},
    ]}
    included = "\n".join(f'          <li class="pg-card"><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in s["included"])
    about = "\n".join(f"          <p>{e(p)}</p>" for p in s["about"])
    who = "\n".join(f"            <li>{e(w)}</li>" for w in s["for_whom"])
    steps_html = "\n".join(f"            <li><div><b>{e(t)}</b><span>{e(d)}</span></div></li>" for t, d in steps)
    area_html = "\n".join(f"            <li>{e(a)}</li>" for a in areas)
    faq_html = "\n".join(f"        <details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in s["faqs"])
    related = "\n".join(
        f'          <li><a href="../{r}/"><b>{e(BY_SLUG[r]["short"])}</b><small>{e(BY_SLUG[r]["lead"][:90].rsplit(" ", 1)[0])}…</small></a></li>'
        for r in s["related"])
    where = "in and around Chikkamagaluru" if civil else "in Chikkamagaluru and across Karnataka"
    body = f"""  <main id="main">
    <section class="pg-hero strong" id="top" aria-labelledby="pg-title">
      <div class="pg-hero-inner">
        <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{prefix}">Home</a></li><li><a href="../#{s['group']}">{group_name}</a></li><li aria-current="page">{e(s['short'])}</li></ol></nav>
        <p class="kicker">{group_name} · Chikkamagaluru</p>
        <h1 id="pg-title">{e(s['h1'][0])} <span>{e(s['h1'][1])}</span></h1>
        <p class="pg-kn" lang="kn">{e(s['kn'])}</p>
        <p class="lead">{e(s['lead'])}</p>
        <div class="pg-cta">
          <a class="btn btn-accent" href="#" data-wa="{e(s['wa'])}">WhatsApp us <span aria-hidden="true">→</span></a>
          <a class="btn btn-line" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a>
        </div>
      </div>
    </section>

    <section class="pg-sec" id="about" aria-labelledby="about-title">
      <div class="pg-wrap">
        <h2 id="about-title">{e(s['short'])} <span>{where}.</span></h2>
        <div class="pg-text">
{about}
        </div>
      </div>
    </section>

    <section class="pg-sec alt" id="included" aria-labelledby="inc-title">
      <div class="pg-wrap">
        <h2 id="inc-title">What's <span>included.</span></h2>
        <ul class="pg-grid">
{included}
        </ul>
      </div>
    </section>

    <section class="pg-sec" id="how" aria-labelledby="how-title">
      <div class="pg-wrap pg-two">
        <div>
          <h2 id="how-title">Who it's <span>for.</span></h2>
          <ul class="pg-list">
{who}
          </ul>
        </div>
        <div>
          <h2>How we <span>work.</span></h2>
          <ol class="pg-steps">
{steps_html}
          </ol>
        </div>
      </div>
    </section>

    <section class="pg-sec alt" id="areas" aria-labelledby="areas-title">
      <div class="pg-wrap">
        <h2 id="areas-title">Areas <span>we serve.</span></h2>
        <p class="pg-text">We're based at Stadium Road, Dantaramakki, Chikkamagaluru (Chikmagalur), and work across the district{'' if civil else ', Karnataka and online'}.</p>
        <ul class="pg-areas">
{area_html}
        </ul>
      </div>
    </section>

    <section class="faq" id="faq" aria-labelledby="faq-title">
      <header class="head">
        <p class="kicker">FAQ</p>
        <h2 id="faq-title">{e(s['short'])}: <span>common questions.</span></h2>
      </header>
      <div class="faq-list">
{faq_html}
      </div>
    </section>

    <section class="pg-sec alt" id="related" aria-labelledby="rel-title">
      <div class="pg-wrap">
        <h2 id="rel-title">Related <span>services.</span></h2>
        <ul class="pg-related">
{related}
        </ul>
      </div>
    </section>

    <section class="pg-band strong" id="contact" aria-labelledby="cta-title">
      <h2 id="cta-title">Talk to Sahyora about {e(s['short'].lower())}.</h2>
      <p>Call or WhatsApp us. We reply the same day, in English or ಕನ್ನಡ.</p>
      <div class="pg-cta">
        <a class="btn btn-accent" href="#" data-wa="{e(s['wa'])}">WhatsApp us <span aria-hidden="true">→</span></a>
        <a class="btn btn-line" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a>
      </div>
    </section>
  </main>
"""
    return head(prefix, s["title"], s["desc"], url, schema) + body + footer(prefix)


def hub_page():
    prefix = "../"
    url = SITE + "services/"
    title = "Digital & Civil Services in Chikkamagaluru | Sahyora"
    desc = "All Sahyora services in Chikkamagaluru (Chikmagalur): websites, apps, SEO, Google & Meta ads, social media, branding, plus building plans, 3D elevation, construction, interiors, JCB rental and labour supply."
    schema = {"@context": "https://schema.org", "@graph": [
        crumbs_schema([("Home", SITE), ("Services", url)]),
        {"@type": "ItemList", "name": "Sahyora services", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": s["short"], "url": f"{SITE}services/{s['slug']}/"} for i, s in enumerate(SERVICES)]},
    ]}

    def cards(group):
        return "\n".join(
            f'          <li><a href="{s["slug"]}/"><b>{e(s["short"])}</b><small>{e(s["lead"])}</small></a></li>'
            for s in SERVICES if s["group"] == group)

    body = f"""  <main id="main">
    <section class="pg-hero strong" id="top" aria-labelledby="pg-title">
      <div class="pg-hero-inner">
        <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{prefix}">Home</a></li><li aria-current="page">Services</li></ol></nav>
        <p class="kicker">Services · Chikkamagaluru</p>
        <h1 id="pg-title">Digital and civil services <span>in Chikkamagaluru.</span></h1>
        <p class="lead">Websites, apps and digital marketing to grow your business, and planning, construction, interiors, earthwork and labour when you need to build. One team, based in Dantaramakki, Chikkamagaluru.</p>
        <div class="pg-cta">
          <a class="btn btn-accent" href="#" data-wa="Hello Sahyora team, I visited your website and have an enquiry.">WhatsApp us <span aria-hidden="true">→</span></a>
          <a class="btn btn-line" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a>
        </div>
      </div>
    </section>
    <section class="pg-sec pg-hub" id="digital" aria-labelledby="dig-title">
      <div class="pg-wrap">
        <h2 id="dig-title">Digital <span>services.</span></h2>
        <p class="pg-text">Get found on Google, get calls and WhatsApp messages, and look like a brand people trust.</p>
        <ul class="pg-related">
{cards('digital')}
        </ul>
      </div>
    </section>
    <section class="pg-sec alt pg-hub" id="civil" aria-labelledby="civ-title">
      <div class="pg-wrap">
        <h2 id="civ-title">Civil <span>works.</span></h2>
        <p class="pg-text">Plans, 3D design, construction, interiors, earthwork and labour supply in and around Chikkamagaluru, with our own machinery.</p>
        <ul class="pg-related">
{cards('civil')}
        </ul>
      </div>
    </section>
  </main>
"""
    return head(prefix, title, desc, url, schema) + body + footer(prefix)


def sitemap():
    urls = [(SITE, "1.0"), (SITE + "services/", "0.8")] + [(f"{SITE}services/{s['slug']}/", "0.8") for s in SERVICES]
    rows = "\n".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>" for u, p in urls)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{rows}
</urlset>
"""


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    for s in SERVICES:
        for r in s["related"]:
            assert r in BY_SLUG, f"{s['slug']}: unknown related page {r}"
        write(ROOT / "services" / s["slug"] / "index.html", service_page(s))
    write(ROOT / "services" / "index.html", hub_page())
    write(ROOT / "sitemap.xml", sitemap())
