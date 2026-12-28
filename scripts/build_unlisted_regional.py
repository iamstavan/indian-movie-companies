#!/usr/bin/env python3
"""Build /home/antigravity/indian_movie_companies/batches/unlisted_regional_cinema.json.

All facts, CINs, financials, credits, status flags, and source URLs are grounded
in verified web research conducted for Wave 2B regional cinema mapping (as of Dec 2026).
"""

import json
from datetime import datetime, timezone

OUTPUT_PATH = "/home/antigravity/indian_movie_companies/batches/unlisted_regional_cinema.json"


def rec(
    company_name,
    brand_or_dba="",
    trading_status="Unlisted",
    primary_vertical="Film Production",
    secondary_verticals=None,
    film_industries=None,
    hq_city="",
    parent_or_group="Independent",
    key_subsidiaries_or_brands=None,
    business_summary="",
    notable_credits_or_scale="",
    website="",
    source_urls=None,
    notes="",
    listing_tier="5_unlisted_indian",
):
    return {
        "company_name": company_name,
        "brand_or_dba": brand_or_dba or company_name,
        "listing_tier": listing_tier,
        "exchanges": [],
        "nse_symbol": "",
        "bse_code": "",
        "isin": "",
        "market_cap_inr_cr": None,
        "market_cap_as_of": "",
        "trading_status": trading_status,
        "primary_vertical": primary_vertical,
        "secondary_verticals": secondary_verticals or [],
        "film_industries": film_industries or [],
        "hq_city": hq_city,
        "parent_or_group": parent_or_group,
        "key_subsidiaries_or_brands": key_subsidiaries_or_brands or [],
        "business_summary": business_summary,
        "notable_credits_or_scale": notable_credits_or_scale,
        "website": website,
        "source_urls": source_urls or [],
        "notes": notes,
    }


companies = [
    # =========================================================================
    # 1. BENGALI (TOLLYWOOD — KOLKATA / WEST BENGAL) [24]
    # =========================================================================
    rec(
        company_name="SVF Entertainment Private Limited",
        brand_or_dba="SVF (formerly Shree Venkatesh Films)",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[
            "Film Exhibition (Multiplexes & Cinemas)",
            "Film Music & Audio Rights",
            "Movie Ecosystem (OTT, Ticketing, Talent & Financing)",
            "Digital Cinema & Film Technology",
        ],
        film_industries=["Bengali (Tollywood)", "Hindi (Bollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="SVF Group (Shrikant Mohta & Mahendra Soni)",
        key_subsidiaries_or_brands=[
            "SVF Cinemas",
            "SVF Music",
            "Hoichoi Technologies Private Limited (OTT)",
            "Hoichoi Studios",
            "SVF Brands",
        ],
        business_summary=(
            "Founded in 1995 by Shrikant Mohta and Mahendra Soni (renamed from Shree Venkatesh Films Pvt Ltd "
            "in March 2017), SVF is Eastern India's largest integrated film studio spanning production, distribution, "
            "television serials, music, digital cinema, exhibition (SVF Cinemas), and Bengali OTT platform Hoichoi. "
            "Entered a multi-film regional co-production partnership with Jio Studios in April 2023."
        ),
        notable_credits_or_scale=(
            "ICRA-rated ([ICRA]BBB+ / [ICRA]A2+ reaffirmed April 2025; standalone operating income figures reported across "
            "three periods: ₹131.4 Cr, ₹216.7 Cr, ₹153.7 Cr with PAT ₹14.5 Cr, ₹17.0 Cr, ₹9.7 Cr; cash accruals >₹20 Cr). "
            "2025–2026 slate includes Shotyi Bole Shotyi Kicchu Nei, Killbill Society, Pokkhirajer Dim (w/ Jio Studios), "
            "Raghu Dakat, Lawho Gouranger Naam Rey, Vijaynagar'er Hirey, Saptadingar Guptodhon, and Sadhak Bamakhyapa."
        ),
        website="https://svf.in/",
        source_urls=[
            "https://en.wikipedia.org/wiki/Shree_Venkatesh_Films",
            "https://www.icra.in/Rating/ShowRationalReportFilePdf/134359",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes=(
            "Prior legal entity SVF Entertainment Media Pvt Ltd (CIN U92112WB1995PTC074345) shows status 'Amalgamated' on MCA; "
            "active operating entity per ICRA Apr 2025 rationale and svf.in is SVF Entertainment Private Limited. "
            "Hoichoi OTT platform is also relevant to Wave 2B OTT/music batch."
        ),
    ),
    rec(
        company_name="Windows Production",
        brand_or_dba="Windows Production House",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Nandita Roy & Shiboprosad Mukherjee)",
        key_subsidiaries_or_brands=["Windows"],
        business_summary=(
            "Acclaimed Kolkata-based Bengali film production house helmed by director-producer duo Nandita Roy and "
            "Shiboprosad Mukherjee, known for commercially successful family dramas, social comedies, and festive tentpoles."
        ),
        notable_credits_or_scale=(
            "Credits include Posto (2017), Belashuru (2022), Fatafati (2023), Raktabeej (2023), Bohurupi (Oct 2024 blockbuster, "
            "₹5 Cr in 6 days on ₹4 Cr budget), Aamar Boss (2025), Raktabeej 2 (2025), Bhanupriya Bhooter Hotel (2026), "
            "Phool Pishi O Edward (2026), Bohurupi: The Golden Daku (Oct 2026), and Familywala (Dec 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
            "https://www.thestatesman.com/entertainment/bohurupi-triumphs-at-the-bengal-box-office-outshines-bollywood-releases-1503354154.html",
        ],
        notes="Consistently ranks among top two Bengali box-office studios alongside SVF.",
    ),
    rec(
        company_name="Surinder Films Private Limited",
        brand_or_dba="Surinder Films",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Movie Ecosystem (OTT, Ticketing, Talent & Financing)"],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Surinder Singh / Nispal Singh)",
        key_subsidiaries_or_brands=["Addatimes (Bengali OTT, acquired 2023)"],
        business_summary=(
            "Founded in 1970 by Surinder Singh as a film distribution company and taken over by his son Nispal Singh "
            "in 1995, Surinder Films is one of Bengal's largest producers and distributors of feature films, television "
            "content, and web series. Acquired Addatimes, India's first Bengali OTT platform, in March 2023."
        ),
        notable_credits_or_scale=(
            "70–100+ Bengali films, 20+ TV shows (>6,000 hrs TV content), 50+ web series/shorts. Credits include Paglu (2011), "
            "Khoka 420 (2013), Sonar Kellay Jawkerdhan (2025), Sharthopor (2025), Mitin: Ekti Khunir Sandhaney (2025), "
            "and Aajo Ardhangini (2026)."
        ),
        website="https://surinderfilms.com/",
        source_urls=[
            "https://en.wikipedia.org/wiki/Surinder_Films",
            "https://surinderfilms.com/about-us/",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Key competitor to SVF; vertically integrated into OTT via 2023 acquisition of Addatimes.",
    ),
    rec(
        company_name="Dev Entertainment Ventures Private Limited",
        brand_or_dba="Dev Entertainment Ventures / DEV",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Deepak 'Dev' Adhikari & Gurupada Adhikari)",
        key_subsidiaries_or_brands=["DEV"],
        business_summary=(
            "Bengali film production and distribution house established by actor-MP Deepak Adhikari (Dev) and "
            "Gurupada Adhikari (active since 2015–2017) in Jodhpur Park, Kolkata, producing big-budget commercial and "
            "period Bengali films."
        ),
        notable_credits_or_scale=(
            "20+ films including Tonic (2021), Projapati (2022), Binodiini: Ekti Natir Upakhyan (2025), Dhumketu (2025, "
            "w/ Dag Creative Media), Raghu Dakat (2025, w/ SVF), Projapati 2 (Dec 2025), DeSu7 (Oct 2026), and "
            "Bike Ambulance Dada (Dec 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
            "https://tracxn.com/d/legal-entities/india/dev-entertainment-ventures-private-limited/__2BoxKL3jDCkWkRia6DGUgrHujUpafi7sHFFoz4veopM",
        ],
        notes="Leading star-led Bengali studio consistently delivering festive Puja/Christmas tentpoles.",
    ),
    rec(
        company_name="Eskay Video Private Limited",
        brand_or_dba="Eskay Movies",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[
            "Film Exhibition (Multiplexes & Cinemas)",
            "Post-Production, Labs & Studio Facilities",
            "Digital Cinema & Film Technology",
        ],
        film_industries=["Bengali (Tollywood)", "Hindi (Bollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Dhanuka Family (Ashok & Himanshu Dhanuka)",
        key_subsidiaries_or_brands=["Eskay Movies", "Eskay Digilab", "High Five Productions Limited (UK)"],
        business_summary=(
            "Incorporated in 1988 by Ashok Dhanuka (and led with son Himanshu Dhanuka), Eskay started in video distribution "
            "before expanding into Bengali film production, distribution, exhibition, cinema digitization, TV serials, and "
            "post-production. Opened UK subsidiary High Five Productions Limited in 2019 for line production and equipment rental."
        ),
        notable_credits_or_scale=(
            "50+ produced films, 200+ acquired titles, 80+ digitized cinemas, 5 owned theatres; announced an 18-film Bengali "
            "slate for 2025 including Oporichito, Jodi Emon Hoto, Babu Shona, Grihostho, Annapurna, Chandrabindoo, "
            "Rabindra Kabya Rahasya, and Saralakkho Holmes, plus Abar Hawa Bodol (2026) and Dear D (2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Eskay_Movies",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="One of the highest-volume theatrical slate producers in Eastern India (also active in Indo-Bangla co-productions).",
    ),
    rec(
        company_name="Jeetz Filmworks Private Limited",
        brand_or_dba="Jeetz Filmworks",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Jeet / Jeetendra Madnani)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Kolkata-based Bengali film production and distribution banner owned by actor-producer Jeet, operating "
            "alongside his earlier banner Grassroot Entertainment to produce commercial action, drama, and period films."
        ),
        notable_credits_or_scale=(
            "13+ theatrical productions credited to Jeetz Filmworks including recent co-production Keu Bole Biplobi Keu Bole Dakat "
            "(Aug 2026, w/ Nandy Movies)."
        ),
        website="https://jeetonline.com/",
        source_urls=[
            "https://en.wikipedia.org/wiki/Jeet_(actor)",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Registered office at Lake Avenue, Kalighat, Kolkata.",
    ),
    rec(
        company_name="Grassroot Entertainment Private Limited",
        brand_or_dba="Grassroot Entertainment",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Jeet / Jeetendra Madnani)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Production house established by Bengali actor Jeet for commercial Bengali feature films and digital shorts, "
            "operating alongside sister studio Jeetz Filmworks."
        ),
        notable_credits_or_scale=(
            "Produced Bindaas (2014) and multiple commercial Bengali star vehicles since 2012; YouTube channel active with "
            "millions of views on legacy film clips."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Jeet_(actor)",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2022",
        ],
        notes="Sister banner to Jeetz Filmworks Private Limited.",
    ),
    rec(
        company_name="Nideas Creations and Productions Private Limited",
        brand_or_dba="Nideas Creations / Nideas Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Prosenjit Chatterjee)",
        key_subsidiaries_or_brands=["Prosenjit Chatterjee Films and Productions LLP (AAT-9842)"],
        business_summary=(
            "Kolkata-based Bengali film and television production house incorporated in 2007 (CIN U92142WB2007PTC119091) "
            "and operated by veteran superstar Prosenjit Chatterjee (origins in 2004 Zee Bangla telefilms)."
        ),
        notable_credits_or_scale=(
            "Credits include Force (2014, w/ Essel Vision), Power (2016), Vijaynagar'er Hirey (Jan 2026 Kakababu film, "
            "co-produced w/ SVF), and Onekdin Por (Jun 2026). Paid-up capital ₹20L per Tofler/MCA records."
        ),
        website="",
        source_urls=[
            "https://www.zaubacorp.com/NIDEAS-CREATIONS-AND-PRODUCTIONS-PRIVATE-LIMITED-U92142WB2007PTC119091",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
            "https://en.wikipedia.org/wiki/Force_(2014_film)",
        ],
        notes="CIN U92142WB2007PTC119091; registered at P-19/1, Old Ballygunge Road, Kolkata.",
    ),
    rec(
        company_name="Camellia Productions Private Limited",
        brand_or_dba="Camellia Productions",
        primary_vertical="Film Production",
        secondary_verticals=["Movie Ecosystem (OTT, Ticketing, Talent & Financing)"],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Camellia Group (Rupa Datta)",
        key_subsidiaries_or_brands=["Fridaay (associated digital platform)"],
        business_summary=(
            "Kolkata-based Bengali film production house backed by Rupa Datta, active in literary detective adaptations, "
            "thrillers, and urban family dramas."
        ),
        notable_credits_or_scale=(
            "Credits include Tirandaj Shabor (2022, dir. Arindam Sil), SVF co-productions (2022), and Kirtaner Por Kirtan "
            "(Jan 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2022",
        ],
        notes="Prominent mid-tier Kolkata studio producing both theatrical and streaming Bengali titles.",
    ),
    rec(
        company_name="Friends Communication",
        brand_or_dba="Friends Communication",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Firdausul Hasan & Probal Halder)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Independent Kolkata film production, distribution, and event management house founded by Film Federation of "
            "India EC member Firdausul Hasan with Probal Halder, backing prestige and literary Bengali cinema."
        ),
        notable_credits_or_scale=(
            "National Award for Best Bengali Feature Film for Mayurakshi (2018); Aparajito (2022, WBFJA Best Film); "
            "Joto Kando Kolkatatei (Sep 2025, Anik Dutta's final film); Korpur (Mar 2026); Winkle Twinkle (Sep 2026)."
        ),
        website="https://www.friendscomm.in/",
        source_urls=[
            "https://www.friendscomm.in/firdausul_hasan.php",
            "https://en.wikipedia.org/wiki/Joto_Kando_Kolkatatei",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Registered at Monohorpukur Road, Kolkata.",
    ),
    rec(
        company_name="Dag Creative Media Private Limited",
        brand_or_dba="Dag Creative Media",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Rana Sarkar)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Active Kolkata-based Bengali film production and distribution company (CIN U74999WB2010PTC153878, inc. Oct 2010) "
            "closely associated with producer Rana Sarkar, backing both festival-circuit dramas and major star tentpoles."
        ),
        notable_credits_or_scale=(
            "Credits include Ranjana Ami Ar Ashbona (2011), Cholochitro Circus (2017), Onko Ki Kothin (2025, IFFI 55th premiere), "
            "Dhumketu (Aug 2025, w/ Dev Entertainment Ventures), and Lawho Gouranger Naam Rey (Dec 2025, w/ SVF)."
        ),
        website="",
        source_urls=[
            "https://www.zaubacorp.com/DAG-CREATIVE-MEDIA-PRIVATE-LIMITED-U74999WB2010PTC153878",
            "https://en.wikipedia.org/wiki/Dhumketu_(2025_film)",
            "https://en.wikipedia.org/wiki/Onko_Ki_Kothin",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
        ],
        notes="CIN U74999WB2010PTC153878; registered at Rasbehari Avenue, Kolkata.",
    ),
    rec(
        company_name="Bengal Talkies",
        brand_or_dba="Bengal Talkies",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Atanu Raychaudhuri & Pranab Kumar Guha)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Kolkata-based Bengali film production house led by producer Atanu Raychaudhuri and industrialist Pranab Kumar Guha "
            "(MD, TEPL Group), delivering family-oriented theatrical hits often in collaboration with Dev Entertainment Ventures."
        ),
        notable_credits_or_scale=(
            "Credits include Sanjhbati (2019), Tonic (2021, top Bengali grosser of 2021), Projapati (2022, ₹14+ Cr gross, "
            "highest Bengali grosser of 2022), Pradhan (2023), and Projapati 2 (Dec 2025)."
        ),
        website="https://bengaltalkies.com/",
        source_urls=[
            "https://bengaltalkies.com/about.html",
            "https://en.wikipedia.org/wiki/Projapati",
            "https://en.wikipedia.org/wiki/Tonic_(film)",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
        ],
        notes="One of the highest hit-ratio banners in post-pandemic Bengali cinema.",
    ),
    rec(
        company_name="Nandy Movies",
        brand_or_dba="Nandy Movies",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Pradip Kumar Nandy)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Rapidly scaling Kolkata-based Bengali film production house led by Pradip Kumar Nandy, mounting an aggressive "
            "multi-director theatrical slate across 2025–2026."
        ),
        notable_credits_or_scale=(
            "2025–2026 credits include Bhaggyolokkhi, Madam Sengupta, Ranna Baati, Bibi Payra, Phera, Keu Bole Biplobi "
            "Keu Bole Dakat (w/ Jeetz Filmworks), Emperor vs Sarat Chandra (dir. Srijit Mukherji), Bishwnno, and "
            "Bike Ambulance Dada (Dec 2026, w/ Dev Entertainment Ventures)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Emerged in 2025–2026 as one of the most active commercial Bengali producers.",
    ),
    rec(
        company_name="Aurora Film Corporation Private Limited",
        brand_or_dba="Aurora Film Corporation",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Bose Family (3rd generation — Anjan Bose)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Founded in 1906 by Anadi Nath Bose in Calcutta (renamed Aurora Film Corporation in 1921), Aurora is one of India's "
            "oldest surviving family-run film production and distribution houses. Distributed/financed Satyajit Ray masterpieces "
            "and pioneered Indian newsreels and children's cinema."
        ),
        notable_credits_or_scale=(
            "Historic credits: Pather Panchali (1955, dist.), Aparajito (1956, co-fin.), Jalsaghar (1958, prod.), "
            "Bhagini Nivedita (1962), Raja Rammohan (1965). Modern active slate includes Kalkokkho (2022) and Adamya (Feb 2026)."
        ),
        website="https://aurorafilmcorporation.com/",
        source_urls=[
            "https://en.wikipedia.org/wiki/Aurora_Film_Corporation",
            "https://aurorafilmcorporation.com/home/productions",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Over 120 years old; NMIC acquired archival costumes and posters from Aurora in 2019.",
    ),
    rec(
        company_name="New Theatres",
        brand_or_dba="New Theatres Calcutta",
        trading_status="Defunct",
        primary_vertical="Film Production",
        secondary_verticals=["Post-Production, Labs & Studio Facilities"],
        film_industries=["Bengali (Tollywood)", "Hindi (Bollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Legacy Studio (founded by B. N. Sircar)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Historic Calcutta film studio founded on 10 February 1931 by Dadasaheb Phalke Award recipient B. N. Sircar. "
            "A defining pillar of India's early talkie era, pioneering playback singing (1935) and producing landmark Bengali "
            "and Hindi literary adaptations with an in-house processing lab."
        ),
        notable_credits_or_scale=(
            "Produced Devdas (1935, dir. P. C. Barua, starring K. L. Saigal / Barua) and foundational 1930s–1940s classics "
            "in Bengali, Hindi, and Assamese. Studio operations ceased historically though legacy library/brand persists."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/New_Theatres",
            "https://en.wikipedia.org/wiki/Devdas_(1935_film)",
            "https://en.wikipedia.org/wiki/Birendranath_Sircar",
        ],
        notes="Included as historic/defunct landmark regional studio alongside Prabhat Film Company and Maharashtra Film Company.",
    ),
    rec(
        company_name="Acropoliis Entertainment Private Limited",
        brand_or_dba="Acropoliis Entertainment",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Kolkata-based Bengali television serial and feature film production company producing flagship daily soaps for "
            "Star Jalsha and Zee Bangla alongside critically acclaimed feature films."
        ),
        notable_credits_or_scale=(
            "Produced National Award-winning feature Nagarkirtan (dir. Kaushik Ganguly) and major TV serials including "
            "Gaatchora, Bokul Kotha, Bodhuboron, Mon Phagun, Sanjher Baati, and Kamala O Sreeman Prithwiraj."
        ),
        website="https://acropoliisentertainment.com/",
        source_urls=[
            "https://acropoliisentertainment.com/",
        ],
        notes="Based at 35 Hindustan Road, Kolkata.",
    ),
    rec(
        company_name="Shadow Films",
        brand_or_dba="M/S Shadow Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent Partnership",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Kolkata-based Bengali motion picture production partnership formed in October 2019 (Udyam UDYAM-WB-10-0046586, "
            "NIC 59111), active in detective franchises and commercial co-productions."
        ),
        notable_credits_or_scale=(
            "Credits include Byomkesh adaptation Durgo Rahasya (co-prod. w/ Dev Entertainment Ventures, dist. PVR INOX Pictures) "
            "and Feluda franchise associations; classified as small enterprise for FY2024–25."
        ),
        website="",
        source_urls=[
            "https://www.thecompanycheck.com/org/shadow-films/c4372811d1",
            "https://en.wikipedia.org/wiki/Byomkesh_Bakshi_in_other_media",
            "https://en.wikipedia.org/wiki/Feluda_(series)",
        ],
        notes="Distinct from Mumbai-based Shadow Films Pvt Ltd (CIN U92100MH2000PTC124055).",
    ),
    rec(
        company_name="Roadshow Films",
        brand_or_dba="Roadshow Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Kolkata-based Bengali film production banner active in commercial co-productions and streaming originals "
            "with major regional houses such as Eskay Movies, SVF, and Shadow Films."
        ),
        notable_credits_or_scale=(
            "Credits include Mafia (2020, w/ Eskay Movies), Malini, and joint Bengali theatrical productions with SVF "
            "and Shadow Films."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2022",
            "https://en.wikipedia.org/wiki/Ishaa_Saha",
            "https://www.tbsnews.net/splash/siam-make-debut-tollywood-alongside-prosenjit-chatterjee-453138",
        ],
        notes="Frequently co-produces with Eskay Movies and Shadow Films.",
    ),
    rec(
        company_name="Angel Digital Private Limited",
        brand_or_dba="Angel Digital / Angel Video",
        primary_vertical="Film Distribution & Syndication",
        secondary_verticals=["Film Production", "Post-Production, Labs & Studio Facilities"],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=["Angel Digital Films", "Uttam Kumar Movies (YouTube catalog)"],
        business_summary=(
            "Kolkata-based entertainment company specializing in classic Bengali film rights aggregation, digital restoration, "
            "home video, syndication, distribution, and production services."
        ),
        notable_credits_or_scale=(
            "Controls one of the largest heritage Bengali film libraries including restored HD versions of Satyajit Ray's "
            "Sonar Kella and Goopy Bagha Phire Elo, plus Uttam Kumar classics. SignalHire estimates revenue $10M–$50M band "
            "(unverified third-party band)."
        ),
        website="",
        source_urls=[
            "https://thebetterindia.com/282184/american-fisherman-restores-old-rare-indian-classic-movies-on-youtube/",
            "https://www.signalhire.com/companies/angel-digital-pvt-ltd",
        ],
        notes="Cornerstone archive custodian of golden-era Bengali cinema; headquartered near Rabindra Sadan, Kolkata.",
    ),
    rec(
        company_name="SSR Cinemas Private Limited",
        brand_or_dba="SSR Cinemas",
        primary_vertical="Film Distribution & Syndication",
        secondary_verticals=["Film Exhibition (Multiplexes & Cinemas)", "Film Production"],
        film_industries=["Bengali (Tollywood)", "Hindi (Bollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Saha Family (Satadeep Saha, Ratan Saha, Shila Saha)",
        key_subsidiaries_or_brands=[
            "SSR Globe Cinemas (Kolkata)",
            "SSR Ajanta Cinema",
            "SSR Ellora Cinema",
            "SSR Rupasi (Agartala)",
            "SSR Cinemas Maheshtala / Durgapur",
        ],
        business_summary=(
            "Incorporated Nov 2009 (CIN U92120WB2009PTC139671), SSR Cinemas is a leading Eastern Region Circuit movie "
            "distributor, regional cinema exhibitor, and growing Bengali film producer. Restored and reopened Kolkata's "
            "heritage Globe Cinema as a dual-plex in October 2024."
        ),
        notable_credits_or_scale=(
            "FY25 revenue ₹42.3 Cr (Tracxn/MCA). Distributed Bengali blockbusters Projapati (2022) and Dhumketu (2025) "
            "plus Hindi hits Simmba, Uri, and Pink in the Eastern circuit; associated/produced DeSu7 (Oct 2026) and Baba (Dec 2026)."
        ),
        website="https://ssrcinemas.com/",
        source_urls=[
            "https://ssrcinemas.com/about-company/",
            "https://tracxn.com/d/legal-entities/india/ssr-cinemas-private-limited/__lRC2ZFetIzYgfagiXdLGiW0E1M1MB0xdJANR-h5lW6w",
            "https://en.wikipedia.org/wiki/Globe_Cinema_(Kolkata)",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Flagged for coordinator dedupe check against Wave 2B exhibition batch (spans distribution, exhibition & production).",
    ),
    rec(
        company_name="Raj Chakraborty Entertainment",
        brand_or_dba="Raj Chakraborty Production House",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Raj Chakraborty)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Kolkata-based Bengali film, television, and telefilm production house led by director-producer Raj Chakraborty, "
            "active from Kasba/Bosepukur, Kolkata."
        ),
        notable_credits_or_scale=(
            "Produced telefilms/features including Katmundu associations, Nimki Phulki franchise, Guti Mallar series, "
            "and Hok Kolorob (Jan 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Raj_Chakraborty",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Active commercial Bengali director-owned production banner.",
    ),
    rec(
        company_name="Ankush Hazra Motion Pictures",
        brand_or_dba="Ankush Hazra Motion Pictures",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent (Ankush Hazra)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Bengali film production banner launched on 15 August 2022 by actor-producer Ankush Hazra focusing on "
            "commercial action thrillers and comedies."
        ),
        notable_credits_or_scale=(
            "Debut production Mirza: Part 1 – Joker (2024); followed by Nari Choritro Bejay Jotil (Jan 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Ankush_Hazra",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Part of the post-2022 wave of actor-led Kolkata production houses.",
    ),
    rec(
        company_name="Kahhak Studios",
        brand_or_dba="Kahhak Studios",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Active Kolkata-based Bengali film production studio collaborating with veteran stars and established "
            "production partners on theatrical dramedies and political thrillers."
        ),
        notable_credits_or_scale=(
            "Produced Shreeman v/s Shreemati (May 2025, starring Mithun Chakraborty & Anjan Dutt) and co-produced Korpur "
            "(Mar 2026, w/ Friends Communication, dir. Arindam Sil)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Emerging active player in 2025–2026 Bengali theatrical market.",
    ),
    rec(
        company_name="Tenth Dimension Entertainment",
        brand_or_dba="Tenth Dimension Entertainment",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bengali (Tollywood)"],
        hq_city="Kolkata, West Bengal",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Kolkata-based Bengali film production company focused on gritty cop thrillers and franchise crime dramas."
        ),
        notable_credits_or_scale=(
            "Produced Mrigaya: The Hunt (Jun 2025, dir. Abhirup Ghosh) and sequel Mrigaya 1.5 (Nov 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Indian_Bengali_films_of_2026",
        ],
        notes="Developing an ongoing Bengali thriller franchise across 2025–2026.",
    ),

    # =========================================================================
    # 2. MARATHI (MAHARASHTRA — MUMBAI / PUNE / KOLHAPUR) [22]
    # =========================================================================
    rec(
        company_name="Everest Entertainment LLP",
        brand_or_dba="Everest Entertainment / Everest Marathi",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Marathi", "Gujarati (Dhollywood)"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent (Sanjay Chhabria)",
        key_subsidiaries_or_brands=["Everest Marathi", "Everest Digital & Music"],
        business_summary=(
            "Founded in 2009 by Sanjay Chhabria, Everest Entertainment LLP is one of the cornerstone studios and rights "
            "syndicators of modern Marathi cinema, commissioning, producing, and distributing across theatrical, TV, home "
            "video, digital, and music verticals — with expanding Gujarati production."
        ),
        notable_credits_or_scale=(
            "25+ produced films and 250+ film rights library. Credits include Mee Shivajiraje Bhosale Boltoy (2009), "
            "Shikshanachya Aaicha Gho, Tukaram (2012), Happy Journey (2014), Mumbai Pune Mumbai 2 (2015), YZ (2016), "
            "Gulkand (Marathi, May 2025), and Umbarro (Gujarati, Jan 2025, est. ₹17 Cr WW)."
        ),
        website="https://www.everestent.in/",
        source_urls=[
            "https://www.everestent.in/about-us",
            "https://en.wikipedia.org/wiki/Hurry_Om_Hurry",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Gujarati_films_of_2025",
        ],
        notes="Dual Marathi-Gujarati powerhouse with deep satellite/music catalog.",
    ),
    rec(
        company_name="Aatpat Production",
        brand_or_dba="Aatpat",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi", "Hindi (Bollywood)"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent (Nagraj Manjule)",
        key_subsidiaries_or_brands=["Aatpat"],
        business_summary=(
            "Founded in 2014 by filmmaker Nagraj Manjule (Kurla West, Mumbai), Aatpat produces socially resonant Marathi "
            "and Hindi cinema, streaming series, and Marathi literary publications."
        ),
        notable_credits_or_scale=(
            "Produced landmark Sairat (2016, ₹110 Cr WW — historic highest-grossing Marathi film; Berlinale 66th premiere), "
            "Pistulya (short), Ghar Banduk Biryani (2023), Jhund (2022 Hindi co-prod), Frame (Jul 2026 w/ Zee Studios), "
            "and Khashaba (with Jio Studios)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Sairat",
            "https://www.productionlist.com/production-contact/aatpat",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
        ],
        notes="Most globally recognized contemporary Marathi auteur production banner.",
    ),
    rec(
        company_name="Planet Marathi Seller Services Private Limited",
        brand_or_dba="Planet Marathi / Planet Marathi OTT",
        trading_status="Insolvent/CIRP",
        primary_vertical="Film Production",
        secondary_verticals=["Movie Ecosystem (OTT, Ticketing, Talent & Financing)"],
        film_industries=["Marathi", "Konkani"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Planet Marathi Group (founded by Akshay Bardapurkar)",
        key_subsidiaries_or_brands=["Planet Marathi OTT", "Planet Bharat", "Planet Goem", "Planet Marathi Talent"],
        business_summary=(
            "Founded in May 2017 by Akshay Bardapurkar (CIN U93000MH2020PTC342101), Planet Marathi produced Marathi films "
            "and operated Planet Marathi OTT (launched 2021). Raised $5M from Vistas Media Capital (Nov 2020) and announced "
            "$5M from A&MA Capital USA (July 2024), before facing investor/vendor cheque-bounce lawsuits and FIRs in 2024–2025."
        ),
        notable_credits_or_scale=(
            "Credits: AB Aani CD (2020), June (2021), Chandramukhi (2022). Admitted into Corporate Insolvency Resolution "
            "Process (CIRP) by NCLT Mumbai Bench-VI on 31 October 2025 (CP (IB) No. 634/MB/2025, Sec 9 IBC); "
            "IRP Rishabh Sethi appointed. Operations reportedly shuttered."
        ),
        website="",
        source_urls=[
            "https://miss-lucy.in/judgments/in-the-matter-of-planet-marathi-seller-services-private-limited-155710/",
            "https://www.indianstartuptimes.com/startup-deep-dive/planet-marathi-deep-dive/",
            "https://en.wikipedia.org/wiki/Planet_Marathi",
            "https://www.freepressjournal.in/mumbai/mumbai-police-register-fir-against-planet-marathi-owner-akshay-bardapurkar-and-associates-for-alleged-85-lakh-fraud",
        ],
        notes="CRITICAL 2025 UPDATE: Insolvent/CIRP per NCLT Mumbai Oct 31, 2025 order; CIN U93000MH2020PTC342101. Founder faces separate personal insolvency petition.",
    ),
    rec(
        company_name="Chalchitra Mandalee",
        brand_or_dba="Chalchitra Mandalee",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai / Pune, Maharashtra",
        parent_or_group="Independent (Hemant Dhome & Kshitee Jog)",
        key_subsidiaries_or_brands=["Chalchitra Sangeetwale"],
        business_summary=(
            "Marathi film production house founded by filmmaker Hemant Dhome and actor-producer Kshitee Jog, known for "
            "heartfelt ensemble dramedies frequently co-produced with Crazy Few Films and Colour Yellow Productions."
        ),
        notable_credits_or_scale=(
            "Credits include Sunny (2022), Jhimma 2 (2023), Fussclass Dabhade (Jan 2025, ₹3.64 Cr), "
            "Krantijyoti Vidyalay Marathi Madhyam (Jan 2026, ₹32.82 Cr WW — #3 Marathi film of 2026), and Jhimma 3 (scheduled Jan 2027)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Chalchitra_Mandalee",
            "https://en.wikipedia.org/wiki/Krantijyoti_Vidyalay_Marathi_Madhyam",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
        ],
        notes="Leading contemporary commercial Marathi production banner.",
    ),
    rec(
        company_name="Vatvruksha Entertainment",
        brand_or_dba="Vatvruksha Production / Vatvruksha Entertainment",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Pune, Maharashtra",
        parent_or_group="Wani Family (Kailas, Jayashree, Kaivalya & Juilee Wani)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi devotional and social-drama film production banner operated by the Wani family in collaboration "
            "with writer-director Pravin Vitthal Tarde."
        ),
        notable_credits_or_scale=(
            "Produced Deool Band (2015) and blockbuster sequel Deool Band 2 (May 2026), which grossed ₹100 Cr worldwide "
            "to rank as the #2 highest-grossing Marathi film of 2026 (behind bilingual Raja Shivaji)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
            "https://culturecrossroads.ca/posts/deool-band-2-teaser-released/",
            "https://mtinews.in/music-of-pravin-tarade-and-pranit-kulkarnis-highly-anticipated-marathi-film-deool-band-launched/",
        ],
        notes="Major 2026 Marathi box-office milestone (₹100 Cr WW club).",
    ),
    rec(
        company_name="Ocean Film Company",
        brand_or_dba="Ocean Film Company",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent (Subodh Khanolkar & partners)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi feature film production banner behind Konkan folk-culture mythological thriller Dashavatar, "
            "marking a breakout pan-regional theatrical strategy including Malayalam-dubbed release."
        ),
        notable_credits_or_scale=(
            "Debut production Dashavatar (Sep 2025, w/ Ocean Art House, presented by Zee Studios) grossed ₹29 Cr WW "
            "as the #1 Marathi film of 2025 and became the first-ever Marathi film to enter the Oscars 2026 contention list."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Dashavatar_(2025_film)",
            "https://www.thehindu.com/entertainment/movies/dashavatar-marathi-movie-box-office-blockbuster-dilip-prabhavalkar-subodh-khanolkar-kantara-cultural-boundaries/article70074469.ece",
            "https://www.livemint.com/entertainment/dashavatar-creates-history-as-first-marathi-film-to-enter-oscars-contention-list-11767544095919.html",
        ],
        notes="First Marathi film to enter the Academy Awards contention pool (Jan 2026).",
    ),
    rec(
        company_name="Ocean Art House",
        brand_or_dba="Ocean Art House Production",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi film production banner collaborating with Ocean Film Company on prestige folklore-driven "
            "theatrical cinema."
        ),
        notable_credits_or_scale=(
            "Co-produced Dashavatar (Sep 2025, ₹29 Cr WW, #1 Marathi film of 2025; Oscars 2026 contention list)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Dashavatar_(2025_film)",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2025",
        ],
        notes="Production partner to Ocean Film Company.",
    ),
    rec(
        company_name="Crazy Few Films LLP",
        brand_or_dba="Crazy Few Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi", "Hindi (Bollywood)"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Commercial ad-film and feature production house founded in 2011 in Mumbai, co-producing hit Marathi "
            "ensemble features alongside Chalchitra Mandalee."
        ),
        notable_credits_or_scale=(
            "Feature credits include Jhimma (2021), Sunny (2022), Jhimma 2 (2023), and Krantijyoti Vidyalay Marathi Madhyam "
            "(Jan 2026, ₹32.82 Cr WW)."
        ),
        website="https://crazyfewfilms.com/",
        source_urls=[
            "https://crazyfewfilms.com/",
            "https://crazyfewfilms.com/long-formats",
            "https://en.wikipedia.org/wiki/Krantijyoti_Vidyalay_Marathi_Madhyam",
        ],
        notes="Long-format feature and TVC production house.",
    ),
    rec(
        company_name="Pratisaad Productions",
        brand_or_dba="Pratisaad Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai / Pune, Maharashtra",
        parent_or_group="Independent (Anish Joag)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Established Marathi feature film production banner founded by producer Anish Joag, delivering "
            "critically and commercially lauded contemporary urban dramas."
        ),
        notable_credits_or_scale=(
            "Credits include Time Please (2013), Double Seat (2015), YZ (2016, w/ Everest Entertainment), "
            "Muramba (2017), and Dhurala (2020)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/YZ_(film)",
            "https://www.moviebuff.com/pratisaad-productions",
        ],
        notes="Known for strong multiplex urban Marathi titles.",
    ),
    rec(
        company_name="Kothare Vision Private Limited",
        brand_or_dba="Kothare Vision / KVPL",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Kothare Family (Mahesh & Adinath Kothare)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Mumbai-based Marathi film, television serial, and web-series production house established in 2008 by "
            "veteran filmmaker Mahesh Kothare and actor-director Adinath Kothare."
        ),
        notable_credits_or_scale=(
            "Produced numerous Marathi TV serials (incl. Star Pravah/Zee Marathi hits), feature films, and OTT web series "
            "(incl. Kolhapur Killing, 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Kothare_Vision",
            "https://en.wikipedia.org/wiki/Adinath_Kothare",
        ],
        notes="One of the longest-running family-owned Marathi TV & film studios.",
    ),
    rec(
        company_name="A & N Cinema's LLP",
        brand_or_dba="A & N Cinema's",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi film production LLP specializing in theatrical horror-thriller entertainment."
        ),
        notable_credits_or_scale=(
            "Co-produced Jarann (Jun 2025, w/ Anees Bazmee Productions & A3 Events & Media Services), which grossed "
            "₹8–10 Cr WW as the #2 highest-grossing Marathi film of 2025."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Jarann",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2025",
        ],
        notes="Distributed Jarann via Panorama Studios.",
    ),
    rec(
        company_name="A3 Events & Media Services",
        brand_or_dba="A3 Events & Media Services",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Events and Marathi feature film production company backing commercial horror, drama, and devotional titles."
        ),
        notable_credits_or_scale=(
            "Co-produced Jarann (Jun 2025, ₹8–10 Cr WW, #2 Marathi film of 2025) and Sammarth (Aug 2026, w/ Thermaline Marketing)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Jarann",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
        ],
        notes="Active across both 2025 and 2026 Marathi theatrical slates.",
    ),
    rec(
        company_name="Panchsheel Entertainments",
        brand_or_dba="Panchsheel Entertainments",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai / Pune, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi film production banner backing mainstream theatrical comedies and ensemble entertainers."
        ),
        notable_credits_or_scale=(
            "Co-produced SuSheela SuJeet (Apr 2025, dir. Prasad Oak, ₹8 Cr WW — #3 Marathi film of 2025)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2025",
        ],
        notes="Co-production partner to Big Brain Productions.",
    ),
    rec(
        company_name="Big Brain Productions",
        brand_or_dba="Big Brain Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi feature film production company producing contemporary comedies and family dramas."
        ),
        notable_credits_or_scale=(
            "Co-produced SuSheela SuJeet (Apr 2025, ₹8 Cr WW, #3 Marathi film of 2025) and Cup Bashi (Jun 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
        ],
        notes="Multi-year active Marathi producer across 2025–2026.",
    ),
    rec(
        company_name="Chalk and Cheese Films",
        brand_or_dba="Chalk and Cheese Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi", "Hindi (Bollywood)"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent (Tushar Hiranandani & Nidhi Parmar Hiranandani)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Mumbai-based production house making prestige Hindi and Marathi films grounded in true stories."
        ),
        notable_credits_or_scale=(
            "Co-produced Ata Thambaycha Naay! (May 2025, w/ Film Jazz & Zee Studios, ₹7.45 Cr WW — swept 6 Filmfare Awards Marathi 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Ata_Thambaycha_Naay!",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2025",
        ],
        notes="Major critical and awards standout of Marathi cinema in 2025–2026.",
    ),
    rec(
        company_name="Film Jazz",
        brand_or_dba="Film Jazz",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent (Dharam Valia)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi film production banner collaborating with Zee Studios and Chalk and Cheese Films on social dramas."
        ),
        notable_credits_or_scale=(
            "Co-produced Ata Thambaycha Naay! (May 2025, ₹7.45 Cr WW, #4 Marathi film of 2025, 6 Filmfare Marathi 2026 wins)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Ata_Thambaycha_Naay!",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2025",
        ],
        notes="Producer Dharam Valia also credited as co-writer.",
    ),
    rec(
        company_name="Ameya Vinod Khopkar Pictures",
        brand_or_dba="AVK Entertainment / Ameya Vinod Khopkar Entertainment",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent (Ameya Khopkar)",
        key_subsidiaries_or_brands=["AVK Entertainment"],
        business_summary=(
            "Prominent Marathi film production and distribution banner led by producer Ameya Khopkar, backing major "
            "comedy franchises and National Award-winning features."
        ),
        notable_credits_or_scale=(
            "Credits include Lai Bhaari (2014 co-prod.), Ye Re Ye Re Paisa franchise (incl. Ye Re Ye Re Paisa 3, Jul 2025), "
            "Bhonga (dist.), Vada Paav (2025), and Punha Ekda Sade Made Teen (Feb 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Lai_Bhaari",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
            "https://in.bookmyshow.com/person/ameya-khopkar/IEIN082409/filmography",
        ],
        notes="Long-running commercial Marathi franchise producer and distributor.",
    ),
    rec(
        company_name="Almonds Creations",
        brand_or_dba="Almonds Creations",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi film production house best known for backing Maratha historical epics directed by Digpal Lanjekar "
            "under the Shri Shivraj Ashtak series."
        ),
        notable_credits_or_scale=(
            "Produced Pawankhind (2022 blockbuster) and cited on Wikipedia Marathi cinema among notable modern Marathi banners."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Marathi_cinema",
            "https://www.youtube.com/@EverestMarathiHits",
        ],
        notes="Historical-genre powerhouse in modern Marathi cinema.",
    ),
    rec(
        company_name="Shree Ganesh Marketing and Films",
        brand_or_dba="Shree Ganesh Marketing & Films",
        primary_vertical="Film Production",
        secondary_verticals=["Film Distribution & Syndication"],
        film_industries=["Marathi"],
        hq_city="Mumbai / Pune, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi film production and marketing banner active in prestige musical and literary adaptations."
        ),
        notable_credits_or_scale=(
            "Co-produced Sangeet Manapmaan (Jan 2025, w/ Jio Studios, ₹2.59 Cr WW) and produced Dukan (Mar 2026, dir. Gajendra Ahire)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2025",
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
        ],
        notes="Active across both 2025 and 2026 Marathi theatrical slates.",
    ),
    rec(
        company_name="Icon De Style Private Limited",
        brand_or_dba="Icon De Style",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Private film production company behind the 2026 Marathi horror-comedy franchise launch Ghabadkund."
        ),
        notable_credits_or_scale=(
            "Produced Ghabadkund (Jun 2026, ₹8.79 Cr WW — #6 highest-grossing Marathi film of 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
        ],
        notes="Launched pitched Marathi cinematic universe with Ghabadkund (2026).",
    ),
    rec(
        company_name="Meliorist Film Studio",
        brand_or_dba="Meliorist Film Studio",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Nagpur / Mumbai, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi independent film production studio producing socially conscious regional dramas and sequels."
        ),
        notable_credits_or_scale=(
            "Produced Jayanti 2 (Sep 2026, dir. Shailesh Narwade, ₹6.24 Cr WW — #8 highest-grossing Marathi film of 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
        ],
        notes="Top-10 Marathi box-office banner in 2026.",
    ),
    rec(
        company_name="Sunflower Studios",
        brand_or_dba="Sunflower Studios",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Marathi film production studio partnering with Zee Studios on commercial family comedies."
        ),
        notable_credits_or_scale=(
            "Co-produced Aga Aga Sunbai! Kay Mhantay Sasubai? (Jan 2026, dir. Kedar Shinde, ₹10.58 Cr WW — #5 Marathi film of 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Marathi_films_of_2026",
        ],
        notes="Strong 2026 commercial theatrical release.",
    ),
    rec(
        company_name="Prabhat Film Company",
        brand_or_dba="Prabhat Studios",
        trading_status="Defunct",
        primary_vertical="Film Production",
        secondary_verticals=["Post-Production, Labs & Studio Facilities"],
        film_industries=["Marathi", "Hindi (Bollywood)"],
        hq_city="Pune, Maharashtra",
        parent_or_group="Legacy Studio (V. Shantaram, V. G. Damle, S. Fattelal, K. Dhaiber, S. Kulkarni)",
        key_subsidiaries_or_brands=["Prabhat Museum (heritage site at FTII Pune)"],
        business_summary=(
            "Legendary Marathi and Hindi studio established in 1929 in Kolhapur (moved to Pune in 1933) by former associates "
            "of Maharashtra Film Company. Alongside Kolkata's New Theatres, defined India's early talkie golden age before "
            "closing formally on 13 October 1953; premises now house the Film and Television Institute of India (FTII)."
        ),
        notable_credits_or_scale=(
            "Produced 45 films over 24 years including Ayodhyecha Raja (1932), Amrit Manthan (1934), Sant Tukaram (1936), "
            "Kunku / Duniya Na Mane (1937), Manoos / Aadmi (1939), Shejari / Padosi (1941), and Ram Shastri (1944)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Prabhat_Film_Company",
            "https://en.wikipedia.org/wiki/Marathi_cinema",
        ],
        notes="Defunct historic studio (1929–1953); campus is a declared heritage site occupied by FTII Pune.",
    ),
    rec(
        company_name="Maharashtra Film Company",
        brand_or_dba="Maharashtra Film Company",
        trading_status="Defunct",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Marathi"],
        hq_city="Kolhapur, Maharashtra",
        parent_or_group="Legacy Studio (Baburao Painter)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Pioneering silent-era Indian film studio founded in 1918 in Kolhapur by Baburao Painter (supported by Shahu "
            "Maharaj of Kolhapur). Trained V. Shantaram, Vishnupant Damle, and Sheikh Fattelal before closing in 1930 with "
            "the advent of sound."
        ),
        notable_credits_or_scale=(
            "Released Sairandhri (1920), India's first significant historical feature film, and foundational silent classics "
            "throughout the 1920s."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Maharashtra_Film_Company",
            "https://en.wikipedia.org/wiki/Baburao_Painter",
        ],
        notes="Defunct historic studio (1918–1930); precursor to Prabhat Film Company.",
    ),

    # =========================================================================
    # 3. PUNJABI (POLLYWOOD — MOHALI / CHANDIGARH / JALANDHAR / DIASPORA) [18]
    # =========================================================================
    rec(
        company_name="White Hill Studios Private Limited",
        brand_or_dba="White Hill Studios",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Punjabi (Pollywood)", "Hindi (Bollywood)"],
        hq_city="New Delhi / Mohali, Punjab (India) & Vancouver, Canada",
        parent_or_group="White Hill Group (Gunbir Singh Sidhu & Manmord Singh Sidhu)",
        key_subsidiaries_or_brands=["White Hill Production India Private Limited", "White Hill Music"],
        business_summary=(
            "Leading Punjabi film production, global distribution, and music house founded in Canada in 2007 by Manmord Sidhu "
            "and expanded into films in 2012 with Gunbir Singh Sidhu (Indian entities: White Hill Production India Pvt Ltd, "
            "CIN U92490PB2012PTC035811 in Mohali; White Hill Studios Pvt Ltd, CIN U92490DL2013PTC246976 in New Delhi)."
        ),
        notable_credits_or_scale=(
            "FY25 revenue ₹42.59 Cr (-76.45% YoY; net loss per MCA filing for DL entity). Blockbusters include Jatt & Juliet "
            "series, Punjab 1984, Carry On Jatta 2, Sardaar Ji 1–2, and Sardaar Ji 3 (Jun 2025, ₹70.10 Cr WW — #1 Punjabi film "
            "of 2025 despite overseas-only release)."
        ),
        website="https://www.whitehillstudios.com/",
        source_urls=[
            "https://www.whitehillstudios.com/about",
            "https://www.thecompanycheck.com/company/white-hill-studios-private-limited/U92490DL2013PTC246976",
            "https://www.zaubacorp.com/WHITE-HILL-PRODUCTION-INDIA-PRIVATE-LIMITED-U92490PB2012PTC035811",
            "https://en.wikipedia.org/wiki/List_of_Punjabi_films_of_2025",
        ],
        notes="White Hill Studios Pvt Ltd CIN U92490DL2013PTC246976; sister Mohali entity U92490PB2012PTC035811. Covers both film production/distribution and White Hill Music (deferred from Wave 2B music batch).",
    ),
    rec(
        company_name="Humble Motion Pictures",
        brand_or_dba="Humble Studios / Humble Motion Pictures",
        primary_vertical="Film Production",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Punjabi (Pollywood)", "Hindi (Bollywood)"],
        hq_city="Mohali, Punjab",
        parent_or_group="Independent (Gippy Grewal)",
        key_subsidiaries_or_brands=["Humble Music", "Big Daddy Films (sister banner, est. 2022)"],
        business_summary=(
            "Mohali-based Punjabi film and music powerhouse launched in 2016 by singer-actor-director Gippy Grewal, "
            "producing franchise comedies, Sikh historical epics, and integrated soundtrack releases under Humble Music."
        ),
        notable_credits_or_scale=(
            "Credits include Ardaas (2016), Ardaas Karaan (2019), Carry On Jatta 3 (2023), Warning, Yaar Mera Titliaan Warga, "
            "and Akaal: The Unconquered (Apr 2025, co-produced w/ Dharma Productions, ₹25 Cr WW — #3 Punjabi film of 2025)."
        ),
        website="https://www.humblestudios.in/",
        source_urls=[
            "https://www.humblestudios.in/",
            "https://en.wikipedia.org/wiki/Gippy_Grewal",
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
            "https://en.wikipedia.org/wiki/List_of_Punjabi_films_of_2025",
        ],
        notes="Sister banner Big Daddy Films (with brother Sippy Grewal) launched in 2022.",
    ),
    rec(
        company_name="Rhythm Boyz Entertainment",
        brand_or_dba="Rhythm Boyz Entertainment INC",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Amritsar, Punjab (India) & Canada",
        parent_or_group="Independent (Karaj Gill & Amrinder Gill)",
        key_subsidiaries_or_brands=["Rhythm Boyz Music"],
        business_summary=(
            "Punjabi film production, distribution, and music label co-founded on 19 March 2013 by Karaj Gill and "
            "actor-singer Amrinder Gill, specializing in clean, family-oriented period romances and diaspora comedies."
        ),
        notable_credits_or_scale=(
            "Blockbuster catalog: Angrej (2015, ₹30.7 Cr), Love Punjab (2016), Bambukat (2016), Chal Mera Putt 1–4 "
            "(part 4 released Aug 2025), Chhalla Mud Ke Nahi Aaya, Jodi (2023), and Maurh (2023)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Karaj_Gill",
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
            "https://en.wikipedia.org/wiki/List_of_Punjabi_films_of_2025",
        ],
        notes="Canada-India cross-border Punjabi studio behind the Chal Mera Putt diaspora franchise.",
    ),
    rec(
        company_name="Omjee Star Studios LLP",
        brand_or_dba="Omjee Group / Omjee's Cine World",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Exhibition (Multiplexes & Cinemas)"],
        film_industries=["Punjabi (Pollywood)", "Hindi (Bollywood)"],
        hq_city="Jalandhar / Chandigarh, Punjab",
        parent_or_group="Omjee Group (Munish Sahni)",
        key_subsidiaries_or_brands=["Omjee's Cine World Private Limited", "Manflix Entertainment Pvt Ltd"],
        business_summary=(
            "Owned and led by Managing Director Munish Sahni, Omjee Group (Omjee's Cine World Pvt Ltd / Omjee Star Studios LLP) "
            "is one of North India's largest Punjabi film distributors, producers, and exhibition groups since 2007."
        ),
        notable_credits_or_scale=(
            "400+ theatrical releases since 2007; credits include Harjeeta, Rabb Da Radio 2, Chal Mera Putt, Mastaney, "
            "Carry On Jatta 3, Yaar Mera Titliyan Warga, Kali Jotta, and Hoshiar Singh (2025)."
        ),
        website="https://omjeegroup.online/",
        source_urls=[
            "https://omjeegroup.online/",
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
            "https://www.thecompanycheck.com/people-profile/munish-sahni/03618707",
        ],
        notes="Also holds distribution presence in Delhi-UP/East Punjab circuits.",
    ),
    rec(
        company_name="Dreamiyata Entertainment Private Limited",
        brand_or_dba="Dreamiyata Entertainment",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)", "Hindi (Bollywood)"],
        hq_city="Mumbai, Maharashtra / Chandigarh",
        parent_or_group="Independent (Ravi Dubey & Sargun Mehta)",
        key_subsidiaries_or_brands=["Dreamiyata Dramaa"],
        business_summary=(
            "Punjabi feature film and Hindi television production company co-founded by actor-producer duo Ravi Dubey "
            "and Sargun Mehta (incorporated 2016; active slate expanded 2019 onward)."
        ),
        notable_credits_or_scale=(
            "Films: Kala Shah Kala (2019), Jhalle (2019), Saunkan Saunkne (2022 blockbuster), Saunkan Saunkanay 2 "
            "(May 2025, ₹16.71 Cr WW — #4 Punjabi film of 2025), Sarbala Ji (Jul 2025). TV hits: Udaariyaan (Colors TV), "
            "Ganga Mai Ki Betiyan."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Ravi_Dubey",
            "https://en.wikipedia.org/wiki/Sargun_Mehta",
            "https://en.wikipedia.org/wiki/List_of_Punjabi_films_of_2025",
        ],
        notes="High-growth crossover studio spanning Pollywood theatrical and Hindi GEC TV.",
    ),
    rec(
        company_name="Naad Sstudios Private Limited",
        brand_or_dba="Naad Sstudios",
        primary_vertical="Film Production",
        secondary_verticals=["Movie Ecosystem (OTT, Ticketing, Talent & Financing)"],
        film_industries=["Punjabi (Pollywood)", "Tamil (Kollywood)", "Malayalam (Mollywood)"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Naad Group (Jatin Sethi & Jai Sethi)",
        key_subsidiaries_or_brands=["Naad Films", "Naad Sstream"],
        business_summary=(
            "Incorporated August 2019 (CIN U65999MH2019PTC329950) by Jatin and Jai Sethi, Naad Sstudios is a multi-regional "
            "production banner spanning Punjabi blockbuster comedies, Tamil films, and a 2025 expansion into Malayalam cinema."
        ),
        notable_credits_or_scale=(
            "FY24 revenue ₹2.33 Cr (net profit, MCA/CompanyCheck). Produced Saunkan Saunkne (2022), Saunkan Saunkanay 2 "
            "(May 2025, ₹16.71 Cr WW), and Annapoorani (Nayanthara's 75th Tamil film, w/ Zee Studios)."
        ),
        website="https://naadgroup.in/entertainment/",
        source_urls=[
            "https://www.thecompanycheck.com/company/naad-sstudios-private-limited/U65999MH2019PTC329950",
            "https://naadgroup.in/entertainment/",
            "https://en.wikipedia.org/wiki/List_of_Punjabi_films_of_2025",
            "https://aninews.in/topic/naad-sstudios/page/1/",
        ],
        notes="CIN U65999MH2019PTC329950; multi-regional studio anchored in Punjabi cinema.",
    ),
    rec(
        company_name="Vehli Janta Films",
        brand_or_dba="Vehli Janta Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Mohali / Chandigarh, Punjab",
        parent_or_group="Vehli Janta Group (Tarsem Jassar & associates)",
        key_subsidiaries_or_brands=["Vehli Janta Records"],
        business_summary=(
            "Prominent Punjabi film production house known for period dramas, Sikh historical epics, and critically "
            "acclaimed family narratives."
        ),
        notable_credits_or_scale=(
            "Credits include Rabb Da Radio (2017), Rabb Da Radio 2 (2019), Sardar Mohammad, Galwakdi, Mastaney (2023), "
            "and Guru Nanak Jahaz (May 2025, ₹36.46 Cr WW — #2 highest-grossing Punjabi film of 2025)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
            "https://en.wikipedia.org/wiki/List_of_Punjabi_films_of_2025",
        ],
        notes="Co-produced Guru Nanak Jahaz with True Roots Productions.",
    ),
    rec(
        company_name="Neeru Bajwa Entertainment",
        brand_or_dba="Neeru Bajwa Entertainment",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Mohali, Punjab / Vancouver, Canada",
        parent_or_group="Independent (Neeru Bajwa)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Actor-producer Neeru Bajwa's Punjabi film production banner championing female-led dramas and family comedies "
            "across India and the North American diaspora."
        ),
        notable_credits_or_scale=(
            "Credits include Channo Kamli Yaar Di, Sargi, Beautiful Billo, Kokka, Es Jahano Door Kitte Chal Jindiye, "
            "Kali Jotta (2023), and Buhe Bariyan (2023)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Neeru_Bajwa",
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
        ],
        notes="Leading female-founded Pollywood production house.",
    ),
    rec(
        company_name="Thind Motion Films",
        brand_or_dba="Thind Motion Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Mohali, Punjab / Canada",
        parent_or_group="Independent (Daljit Thind)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Major Punjabi production banner backing high-grossing diaspora romantic comedies and Diljit Dosanjh vehicles."
        ),
        notable_credits_or_scale=(
            "Credits include Honsla Rakh (2021), Aaja Mexico Challiye (2022), Babe Bhangra Paunde Ne (2022), Sher Bagga (2022), "
            "and Jodi (2023)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
        ],
        notes="Frequently partners with Diljit Dosanjh and Story Time Productions.",
    ),
    rec(
        company_name="Villagers Film Studio",
        brand_or_dba="Villagers Film Studio",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Chandigarh / Mohali, Punjab",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Punjabi film production and distribution house known for culturally rooted, music-driven comedies and sports dramas."
        ),
        notable_credits_or_scale=(
            "Credits include Laung Laachi (2018), Harjeeta (2018, National Award), and Guddiyan Patole (2019)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
        ],
        notes="Listed among main Punjabi cinema distributors on Wikipedia.",
    ),
    rec(
        company_name="Ohri Productions Private Limited",
        brand_or_dba="Ohri Productions",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Jalandhar, Punjab",
        parent_or_group="Ohri Group (Vivek Ohri)",
        key_subsidiaries_or_brands=["Yellow Music", "Globe Moviez Private Limited"],
        business_summary=(
            "Jalandhar-based Punjabi film production, financing, and distribution company launched by Vivek Ohri in 2009, "
            "integrated with music label Yellow Music and theatrical distributor Globe Moviez Pvt Ltd."
        ),
        notable_credits_or_scale=(
            "Credits include Mel Karade Rabba (2010), Jihne Mera Dil Luteya (2011), Shareek (2015), Mukhtiar Chadha (2015), "
            "Jindua (2017), Blackia (2019), Blackia 2 (2024), Fer Mamlaa Gadbad Hai (2024), and Sarpanch (2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Vivek_Ohri",
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
        ],
        notes="One of the founding pillars of modern post-2009 Pollywood.",
    ),
    rec(
        company_name="Shri Narotam Ji Productions",
        brand_or_dba="Shri Narotam Ji Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Chandigarh / Punjab",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Punjabi feature film production house producing emotional romantic dramas and period narratives."
        ),
        notable_credits_or_scale=(
            "Credits include Surkhi Bindi (2019), Qismat 2 (2021), Moh (2022), Bajre Da Sitta (2022), Paune 9, and Sarabha."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
        ],
        notes="Collaborates frequently with director Jagdeep Sidhu and Sargun Mehta.",
    ),
    rec(
        company_name="Studio 7 Production",
        brand_or_dba="Studio 7 Production",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Mohali / Chandigarh, Punjab",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Punjabi film production and theatrical distribution house listed among the industry's main distributors."
        ),
        notable_credits_or_scale=(
            "Credits include Mitti Na Pharol Jogiya, 22g Tussi Ghaint Ho, Gun & Goal, Sargi, Balle O Challak Sajjna, "
            "and Sohreyan Da Pind Aa Gya (2022)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
        ],
        notes="Dual production and regional distribution footprint in East Punjab.",
    ),
    rec(
        company_name="Batra Showbiz",
        brand_or_dba="Batra Showbiz Private Limited",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)", "Hindi (Bollywood)"],
        hq_city="Chandigarh / Mumbai",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Punjabi and Hindi feature film production banner behind several youth-oriented Punjabi comedy franchises "
            "of the 2010s."
        ),
        notable_credits_or_scale=(
            "Credits include Jihne Mera Dil Luteya (2011), Yaar Anmulle (2011), Pure Punjabi (2012), Viyah 70km (2013), "
            "Kacche Dhaagey (2016), Yaar Anmulle 2 (2017), and Jugni Yaaran Di (2019)."
        ),
        website="",
        source_urls=[
            "https://www.moviebuff.com/batra-showbiz",
        ],
        notes="Early catalyst of the 2010s Pollywood college-comedy boom.",
    ),
    rec(
        company_name="PTC Motion Pictures",
        brand_or_dba="PTC Motion Pictures / PTC Network",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Movie Ecosystem (OTT, Ticketing, Talent & Financing)"],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Mohali / New Delhi",
        parent_or_group="PTC Network (Rabindra Narayan)",
        key_subsidiaries_or_brands=["PTC Punjabi", "PTC Play (OTT)", "PTC Music"],
        business_summary=(
            "Feature film production, marketing, and global diaspora distribution arm of PTC Network, integrated with "
            "PTC Punjabi broadcast channels and the PTC Play streaming app."
        ),
        notable_credits_or_scale=(
            "Produced/distributed Disco Singh (2014), Zorawar (2016), and historical drama Baghi Di Dhee (2022)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Baghi_Di_Dhee",
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
            "https://www.adgully.com/baghi-di-dhee--a-must-watch-film-125494.html",
        ],
        notes="Listed among main Punjabi distributors on Wikipedia.",
    ),
    rec(
        company_name="Gillz Network",
        brand_or_dba="Gillz Network",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Punjab / Canada",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Punjabi entertainment, digital media, and film production house collaborating on high-grossing diaspora releases."
        ),
        notable_credits_or_scale=(
            "Co-producer on top all-time Punjabi grossing titles alongside Rhythm Boyz Entertainment and Omjee Star Studios."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
            "https://indiancine.ma/productionCompany=Gillz_Network",
        ],
        notes="Cited in Wikipedia's highest-grossing Punjabi films table.",
    ),
    rec(
        company_name="Amberdeep Productions",
        brand_or_dba="Amberdeep Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Punjabi (Pollywood)"],
        hq_city="Mohali, Punjab",
        parent_or_group="Independent (Amberdeep Singh)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Production house of prolific Punjabi writer-director Amberdeep Singh (Angrej, Qismat, Love Punjab), "
            "producing original theatrical dramas and comedies."
        ),
        notable_credits_or_scale=(
            "Produced Mithde (Mar 2025, ₹2.23 Cr WW — #6 highest-grossing Punjabi film of 2025)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Punjabi_films_of_2025",
        ],
        notes="Active writer-director-led Pollywood banner.",
    ),
    rec(
        company_name="Bosna Digital Entertainment Private Limited",
        brand_or_dba="Chaupal / Chaupal OTT",
        primary_vertical="Movie Ecosystem (OTT, Ticketing, Talent & Financing)",
        secondary_verticals=["Film Production & Distribution"],
        film_industries=["Punjabi (Pollywood)", "Haryanvi", "Bhojpuri"],
        hq_city="Chandigarh",
        parent_or_group="Pitaara TV / Sandeep Bansal",
        key_subsidiaries_or_brands=["Chaupal OTT", "Chaupal Studios"],
        business_summary=(
            "Operating entity of Chaupal, launched in August 2021 by Punjabi movie channel Pitaara TV (MD Sandeep Bansal) "
            "as a global multi-regional SVOD platform streaming original movies and web series in Punjabi, Haryanvi, and Bhojpuri."
        ),
        notable_credits_or_scale=(
            "FY25 revenue estimated at ₹62.4 Cr (+140.7% YoY from ₹25.9 Cr in FY24, Indian Startup Times aggregator citing "
            "MCA data). Raised ~$3.8M–$4.8M total seed funding; global launch across US, Canada, UK, UAE, Australia."
        ),
        website="https://www.chaupal.com/",
        source_urls=[
            "https://en.wikipedia.org/wiki/Chaupal_(streaming_service)",
            "https://www.indianstartuptimes.com/startup-deep-dive/chaupal-deep-dive/",
            "https://www.chaupal.com/",
        ],
        notes="Deferred to regional batch by Wave 2B OTT/music batch (#20) — unique single record here.",
    ),

    # =========================================================================
    # 4. GUJARATI (DHOLLYWOOD — AHMEDABAD / SURAT / MUMBAI) [14]
    # =========================================================================
    rec(
        company_name="CineMan Productions Limited",
        brand_or_dba="CineMan Productions",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Movie Ecosystem (OTT, Ticketing, Talent & Financing)"],
        film_industries=["Gujarati (Dhollywood)", "Hindi (Bollywood)"],
        hq_city="Ahmedabad, Gujarat",
        parent_or_group="Independent (Abhishek Jain, Mikhil Musale, Anish Shah)",
        key_subsidiaries_or_brands=["Oho Gujarati (OTT — founder-affiliated)"],
        business_summary=(
            "Founded in 2010 by Abhishek Jain, Mikhil Musale, and Anish Shah, CineMan Productions pioneered the urban "
            "revival of modern Gujarati cinema alongside ad films, TVCs, corporate films, and web series. Founder Abhishek Jain "
            "also launched Oho Gujarati, India's first exclusive Gujarati OTT platform."
        ),
        notable_credits_or_scale=(
            "Credits include Kevi Rite Jaish (2012), Bey Yaar (2014), Wrong Side Raju (2016), and Hum Do Hamare Do (2021, "
            "Hindi associate producer w/ Maddock Films)."
        ),
        website="https://cineman.in/",
        source_urls=[
            "https://en.wikipedia.org/wiki/CineMan_Productions",
            "https://en.wikipedia.org/wiki/Abhishek_Jain",
            "https://cineman.in/",
        ],
        notes="Seminal modern urban Gujarati production banner.",
    ),
    rec(
        company_name="Manifest Films",
        brand_or_dba="Manifest Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Ahmedabad / Rajkot, Gujarat",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Gujarati film production banner that co-produced the historic sleeper devotional hit Laalo – Krishna Sada Sahaayate, "
            "which single-handedly reshaped Gujarati box-office economics in 2025."
        ),
        notable_credits_or_scale=(
            "Lead producer of Laalo – Krishna Sada Sahaayate (Oct 2025; Hindi dub Jan 2026), which grossed est. ₹120 Cr WW "
            "on a ~₹50L budget — the first Gujarati film ever to cross ₹100 Cr WW and #1 all-time Gujarati film (lifting "
            "Gujarati annual box office +189% to ₹242 Cr per Ormax 2025)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Laalo_%E2%80%93_Krishna_Sada_Sahaayate",
            "https://en.wikipedia.org/wiki/List_of_Gujarati_films_of_2025",
            "https://indianexpress.com/article/entertainment/regional/biggest-box-office-hit-2025-laalo-made-with-rs-10-rs-120-cr-box-office-10477525/",
        ],
        notes="Historic 2025 ROI phenomenon across all of Indian cinema.",
    ),
    rec(
        company_name="Jay Vyas Productions",
        brand_or_dba="Jay Vyas Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Gujarat",
        parent_or_group="Independent (Jay Vyas)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Gujarati feature film production banner led by producer Jay Vyas, backing devotional and regional dramas."
        ),
        notable_credits_or_scale=(
            "Lead co-producer of Laalo – Krishna Sada Sahaayate (Oct 2025, est. ₹120 Cr WW — #1 all-time Gujarati film)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Laalo_%E2%80%93_Krishna_Sada_Sahaayate",
            "https://en.wikipedia.org/wiki/List_of_Gujarati_films_of_2025",
        ],
        notes="Co-producer alongside Manifest Films on Laalo.",
    ),
    rec(
        company_name="Jannock Films LLP",
        brand_or_dba="Jannock Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)", "Marathi", "Hindi (Bollywood)"],
        hq_city="Ahmedabad, Gujarat",
        parent_or_group="Independent (Vaishal Shah)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Founded by hitmaker producer Vaishal Shah, Jannock Films LLP is one of Gujarati cinema's most consistent "
            "commercial studios, frequently partnering with Anand Pandit Motion Pictures on box-office comedies."
        ),
        notable_credits_or_scale=(
            "Credits include Chhello Divas (2015), Karsandas Pay & Use (2017), Shu Thayu? (2018), Chehre (2021 Hindi), "
            "Fakt Mahilao Maate (2022, ₹20.4 Cr WW), 3 Ekka (2023, ₹34.2 Cr WW), Fakt Purusho Maate (2024, ₹8.4 Cr WW), "
            "Musafiraa (2024 Marathi), Chaniya Toli (Oct 2025, ₹23 Cr WW — #2 Gujarati film of 2025), and Asambhauuu (2026)."
        ),
        website="https://jannockfilms.com/",
        source_urls=[
            "https://en.wikipedia.org/wiki/Vaishal_Shah",
            "https://en.wikipedia.org/wiki/List_of_Gujarati_films_of_2025",
            "https://www.sacnilk.com/box-office-records/top-gujarati-movies-opening-week-collection",
        ],
        notes="Multi-regional (Gujarati, Marathi, Hindi) commercial production powerhouse.",
    ),
    rec(
        company_name="Soul Sutra Films Private Limited",
        brand_or_dba="Soul Sutra / Soul Sutra LLP",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent (Parthiv Gohil & Manasi Parekh Gohil)",
        key_subsidiaries_or_brands=["Soul Sutra Studios"],
        business_summary=(
            "Mumbai-based Gujarati film and web-series production house founded by singer-actor duo Parthiv Gohil and "
            "Manasi Parekh Gohil, combining critical awards acclaim with mainstream box-office hits."
        ),
        notable_credits_or_scale=(
            "Produced Golkeri (2020), Kutch Express (2023, 3 National Film Awards), Jhamkudi (2024 horror-comedy, ₹17–25 Cr WW), "
            "Shubhchintak (May 2025), Mitrata (2026), and co-produced Laalo – Krishna Sada Sahaayate (2025, ₹120 Cr WW)."
        ),
        website="https://soulsutraindia.com/",
        source_urls=[
            "https://soulsutraindia.com/",
            "https://en.wikipedia.org/wiki/Shubhchintak",
            "https://en.wikipedia.org/wiki/Laalo_%E2%80%93_Krishna_Sada_Sahaayate",
        ],
        notes="National Award-winning and blockbuster Gujarati studio; also creates web series (Do Not Disturb S1–S2).",
    ),
    rec(
        company_name="R.D. Brothers Movies",
        brand_or_dba="RD Brothers Movies",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Gujarat",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Gujarati film production banner partnering closely with Soul Sutra on theatrical horror-comedies, thrillers, "
            "and devotional blockbusters."
        ),
        notable_credits_or_scale=(
            "Co-produced Jhamkudi (2024, ₹17.15–25 Cr WW), Shubhchintak (May 2025), and Laalo – Krishna Sada Sahaayate "
            "(Oct 2025, est. ₹120 Cr WW)."
        ),
        website="",
        source_urls=[
            "https://www.soulsutraindia.com/films",
            "https://en.wikipedia.org/wiki/Shubhchintak",
            "https://en.wikipedia.org/wiki/Laalo_%E2%80%93_Krishna_Sada_Sahaayate",
        ],
        notes="Three consecutive commercial Gujarati wins across 2024–2025.",
    ),
    rec(
        company_name="Big Box Series Private Limited",
        brand_or_dba="Big Box Series",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)", "Hindi (Bollywood)"],
        hq_city="Ahmedabad, Gujarat",
        parent_or_group="Independent (Krishnadev Yagnik)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Production company owned by acclaimed Gujarati director-writer Krishnadev Yagnik (creator of Vash, remade "
            "in Hindi as Shaitaan), producing high-concept thrillers, dramas, and comedies."
        ),
        notable_credits_or_scale=(
            "Credits include Vash (2023, 71st National Film Award for Best Gujarati Feature Film), Vash Level 2 (Aug 2025, "
            "₹16 Cr WW — #4 Gujarati film of 2025), Roop Swaroop (2026 web film), and Goldhaana (scheduled Feb 2027)."
        ),
        website="https://bigboxseries.com/",
        source_urls=[
            "https://bigboxseries.com/",
            "https://en.wikipedia.org/wiki/Vash_Level_2",
            "https://en.wikipedia.org/wiki/Krishnadev_Yagnik",
        ],
        notes="Behind one of India's biggest regional-to-Hindi horror IP exports (Vash -> Shaitaan).",
    ),
    rec(
        company_name="Belvedere Films",
        brand_or_dba="Belvedere Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Ahmedabad, Gujarat",
        parent_or_group="Independent (co-founded by Krishnadev Yagnik)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Ahmedabad-based film production house established in 2015 that catalyzed Gujarati cinema's modern youth-comedy wave."
        ),
        notable_credits_or_scale=(
            "Produced cult-classic Chhello Divas (2015, remade in Hindi as Days of Tafree), Karsandas Pay & Use (2017), "
            "and Shu Thayu? (2018) — all among highest-grossing Gujarati films of their era."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Krishnadev_Yagnik",
            "https://bigboxseries.com/",
        ],
        notes="Foundational urban Gujarati production banner.",
    ),
    rec(
        company_name="KS Entertainment Studios",
        brand_or_dba="K S Entertainment Studios",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Ahmedabad, Gujarat",
        parent_or_group="Independent (Kalpesh Soni & Krunal Soni)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Gujarati film production studio led by Kalpesh Soni and Krunal Soni, focusing on franchise psychological "
            "horror-thrillers with bilingual Gujarati-Hindi theatrical rollouts."
        ),
        notable_credits_or_scale=(
            "Co-produced Vash Level 2 / Vash Vivash Level 2 (Aug 2025, est. ₹16 Cr WW — #4 Gujarati film of 2025, "
            "w/ Ananta Businesscorp, Patel Processing Studios & Big Box Series)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Vash_Level_2",
            "https://en.wikipedia.org/wiki/List_of_Gujarati_films_of_2025",
        ],
        notes="Top-4 Gujarati box-office banner in 2025.",
    ),
    rec(
        company_name="Jeegar Chauhan Productions",
        brand_or_dba="Jeegar Chauhan Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Ahmedabad, Gujarat",
        parent_or_group="Independent (Jeegar Chauhan)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Prolific Gujarati feature film production house founded by producer Jeegar Chauhan (active since 2018), "
            "backing commercial dramas, comedies, and courtroom stories."
        ),
        notable_credits_or_scale=(
            "Credits include Dhuandhaar (2021), Sonu Tane Mara Par Bharoso Nai Ke (2022), Congratulations (2023), "
            "Lagan Special (2024), Locha Laapsi (2024), and All The Best Pandya (Mar 2025, est. ₹14 Cr WW — #6 Gujarati film of 2025)."
        ),
        website="",
        source_urls=[
            "https://simple.wikipedia.org/wiki/Jeegar_Chauhan",
            "https://en.wikipedia.org/wiki/List_of_Gujarati_films_of_2025",
            "https://www.sacnilk.com/box-office-records/top-gujarati-movies-opening-week-collection",
        ],
        notes="Consistent annual release slate in Dhollywood.",
    ),
    rec(
        company_name="Amdavad Films Private Limited",
        brand_or_dba="Amdavad Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Ahmedabad, Gujarat",
        parent_or_group="Independent (Manish Saini & Amruta Sanjay Parande)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Ahmedabad-based private film production company incorporated August 2016 (CIN U74999GJ2016PTC093162) "
            "and led by National Award-winning filmmaker Manish Saini."
        ),
        notable_credits_or_scale=(
            "Produced Jai Mata Ji - Let's Rock (May 2025, est. ₹8 Cr WW — #7 Gujarati film of 2025) and "
            "active Gujarati musical drama slate (incl. Bhai Band)."
        ),
        website="",
        source_urls=[
            "https://www.zaubacorp.com/AMDAVAD-FILMS-PRIVATE-LIMITED-U74999GJ2016PTC093162",
            "https://en.wikipedia.org/wiki/List_of_Gujarati_films_of_2025",
        ],
        notes="CIN U74999GJ2016PTC093162; registered in Paldi, Ahmedabad.",
    ),
    rec(
        company_name="Vijaygiri FilmOs",
        brand_or_dba="Vijaygiri Filmos Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Ahmedabad, Gujarat",
        parent_or_group="Independent (Vijaygiri Bava & Twinkle Bava)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Gujarati film production banner run by director-writer Vijaygiri Bava and producer Twinkle Bava, blending "
            "literature-driven dramas with high-concept period and conservation films."
        ),
        notable_credits_or_scale=(
            "Credits include Premji: Rise of a Warrior (2015, 10 Gujarat State Awards), Montu Ni Bittu (2019), "
            "21mu Tiffin (2021), Kasoombo (2024, ₹9.55 Cr WW), and Amba (Dec 2026, #1 listed 2026 Gujarati film table entry)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Vijaygiri_Bava",
            "https://en.wikipedia.org/wiki/List_of_Gujarati_films_of_2026",
            "https://rashtratimes.in/2026/11/ambatrailer-out-a-gripping-tale-of-lion-human-bond-and-faith-in-the-forests-of-gir/",
        ],
        notes="Co-produced Amba (Dec 2026) with NeemTree Entertainment.",
    ),
    rec(
        company_name="NeemTree Entertainment",
        brand_or_dba="NeemTree Entertainment",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Gujarat",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Emerging Gujarati film production and presentation banner backing devotional, conservation, and mythological cinema."
        ),
        notable_credits_or_scale=(
            "Co-producer of Laalo – Krishna Sada Sahaayate (Oct 2025, est. ₹120 Cr WW) and presenter of Amba (Dec 2026, "
            "w/ Vijaygiri FilmOs)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Laalo_%E2%80%93_Krishna_Sada_Sahaayate",
            "https://en.wikipedia.org/wiki/List_of_Gujarati_films_of_2026",
        ],
        notes="Breakout 2025–2026 Dhollywood banner.",
    ),
    rec(
        company_name="Rupam Entertainment Private Limited",
        brand_or_dba="Rupam Entertainment",
        primary_vertical="Film Distribution & Syndication",
        secondary_verticals=["Film Production"],
        film_industries=["Gujarati (Dhollywood)"],
        hq_city="Ahmedabad, Gujarat",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Leading Gujarat-circuit theatrical film distribution company handling wide commercial rollouts for top "
            "contemporary Gujarati releases."
        ),
        notable_credits_or_scale=(
            "Listed among key Gujarati cinema houses on Wikipedia; distributed Shubhchintak (2025) and Amba (Dec 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Gujarati_cinema",
            "https://en.wikipedia.org/wiki/Shubhchintak",
            "https://rashtratimes.in/2026/11/ambatrailer-out-a-gripping-tale-of-lion-human-bond-and-faith-in-the-forests-of-gir/",
        ],
        notes="Core theatrical distributor across Gujarat/Saurashtra circuits.",
    ),

    # =========================================================================
    # 5. BHOJPURI (BIHAR / EASTERN UP / MUMBAI) [7]
    # =========================================================================
    rec(
        company_name="Yashi Films Private Limited",
        brand_or_dba="Yashi Films",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Bhojpuri", "Hindi (Bollywood)", "Regional"],
        hq_city="Mumbai, Maharashtra (offices: Patna, Delhi, Kolkata)",
        parent_or_group="Independent (Abhay Sinha)",
        key_subsidiaries_or_brands=["International Bhojpuri Film Awards (IBFA)"],
        business_summary=(
            "Founded in 2004 by Abhay Sinha (IMPPA President, elected Vice President of FIAPF in Cannes in May 2025), "
            "Yashi Films is the largest Bhojpuri film production, satellite syndication, distribution, and events house, "
            "also creating the global International Bhojpuri Film Awards (IBFA)."
        ),
        notable_credits_or_scale=(
            "150+ feature films across languages (75+ Bhojpuri titles) and 5,000+ TV episodes; pioneering Northern India "
            "distributor of 50+ big-budget Hindi/English/Bhojpuri films."
        ),
        website="https://www.yashifilms.com/",
        source_urls=[
            "https://www.yashifilms.com/",
            "https://indiantelevision.com/news-headline/from-bhojpuri-to-global-bigwig-abhay-sinha-s-star-turn-at-fiapf-250523/",
            "https://en.wikipedia.org/wiki/Bhojpuri_cinema",
        ],
        notes="Abhay Sinha elected FIAPF VP in May 2025 — major milestone for regional Indian producers.",
    ),
    rec(
        company_name="Nirahua Entertainment Private Limited",
        brand_or_dba="Nirahua Entertainment / NEPL",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Bhojpuri"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent (Dinesh Lal Yadav 'Nirahua' & Pravesh Lal Yadav)",
        key_subsidiaries_or_brands=["Nirahua Music World"],
        business_summary=(
            "Independent Bhojpuri film production and distribution house founded by actor-singer-former MP Dinesh Lal Yadav "
            "('Nirahua') and Pravesh Lal Yadav (incorporated Jan 2010, CIN U92100MH2010PTC199406; active banner since 2008)."
        ),
        notable_credits_or_scale=(
            "FY23 revenue ₹1.86 Cr (Tracxn/MCA). Behind top-grossing Bhojpuri blockbusters including Nirahua Rickshawala "
            "(2008), Nirahua Hindustani (2014), Patna Se Pakistan (2015), and Border (2018, ₹19 Cr gross)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Dinesh_Lal_Yadav",
            "https://en.wikipedia.org/wiki/Bhojpuri_cinema",
            "https://tracxn.com/d/legal-entities/india/nirahua-entertainment-private-limited/__C2VphnE6Y-glCzlH9TJ71sqcbq6FS4cspxS8HtGa7fM",
        ],
        notes="CIN U92100MH2010PTC199406; flagship star-led Bhojpuri studio.",
    ),
    rec(
        company_name="Renu Vijay Films Entertainment",
        brand_or_dba="Renu Vijay Films Entertainment",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Bhojpuri"],
        hq_city="Patna, Bihar / Mumbai",
        parent_or_group="Independent (Nishant Ujjwal)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "High-output Bhojpuri commercial film production and distribution banner led by producer Nishant Ujjwal, "
            "delivering theatrical family dramas and romantic sequels across Bihar, Jharkhand, and UP."
        ),
        notable_credits_or_scale=(
            "Credits include Mehndi Laga Ke Rakhna 3 (2020) and multiple commercial Bhojpuri franchises starring "
            "Pradeep Pandey Chintu and Khesari Lal Yadav."
        ),
        website="",
        source_urls=[
            "https://filminformation.com/featured/mehndi-laga-ke-rakhna-to-be-revived-in-bihar-cinemas-tomorrow-22-october-2020/",
        ],
        notes="Active theatrical distributor and producer in the Bihar-UP Bhojpuri circuit.",
    ),
    rec(
        company_name="J.R. Production House",
        brand_or_dba="JR Production House",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Bhojpuri", "Punjabi (Pollywood)"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Cross-regional film production company producing commercial Bhojpuri theatrical releases alongside "
            "major Punjabi co-productions."
        ),
        notable_credits_or_scale=(
            "Produced Bhojpuri release Mere Husband Ki Shadi Hai (Feb 2025, starring Dinesh Lal Yadav, Amrapali Dubey & "
            "Kajal Raghwani) and co-credited on top all-time Punjabi grossing titles on Wikipedia."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Bhojpuri_films_of_2025",
            "https://en.wikipedia.org/wiki/Punjabi_cinema",
        ],
        notes="Notable bridge producer between Bhojpuri and Punjabi commercial industries.",
    ),
    rec(
        company_name="SRK Music Private Limited",
        brand_or_dba="SRK Music Films / SRK Music Bhojpuri",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Bhojpuri"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=["SRK Music Bhojpuri (2.79M+ YouTube subscribers)"],
        business_summary=(
            "Major Bhojpuri film production, theatrical distribution, music, and digital movie syndication company "
            "listed among Bhojpuri cinema's main distributors."
        ),
        notable_credits_or_scale=(
            "2,100+ videos / 2.79M subscribers on SRK Music Bhojpuri (~7 uploads/week); active 2025–2026 film slate "
            "including March 2025 theatrical release, Sasural Genda Phool, Gungi Bahu, and Bahu Ka Insaf (Dec 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Bhojpuri_cinema",
            "https://en.wikipedia.org/wiki/List_of_Bhojpuri_films_of_2025",
            "https://www.nexlev.io/youtube-stats/@srkbhojpuri/videos?sort=popular",
        ],
        notes="Dual film-and-YouTube distribution engine typical of modern Bhojpuri economics.",
    ),
    rec(
        company_name="Global Music Junction Private Limited",
        brand_or_dba="GMJ / GMJ Bhojpuri",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Bhojpuri"],
        hq_city="Mumbai / Delhi NCR",
        parent_or_group="Independent (Rajkumar Singh)",
        key_subsidiaries_or_brands=["GMJ - Global Music Junction - Bhojpuri"],
        business_summary=(
            "Bhojpuri music-and-film studio producing theatrical feature films, digital movie premieres, and large-scale "
            "Bhojpuri soundtrack catalogs."
        ),
        notable_credits_or_scale=(
            "Credited producer on Wikipedia's List of Bhojpuri films of 2025 (Feb 2025 release); active 2025–2026 "
            "full-movie slate including Balma Bada Nadan 2 (Oct 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Bhojpuri_films_of_2025",
            "https://www.youtube.com/watch?v=Opgov4EmiZI",
        ],
        notes="Key digital-first Bhojpuri studio.",
    ),
    rec(
        company_name="DRJ Films",
        brand_or_dba="DRJ Films Bhojpuri",
        primary_vertical="Film Distribution & Syndication",
        secondary_verticals=["Film Production"],
        film_industries=["Bhojpuri"],
        hq_city="Mumbai / Bihar",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=["DRJ Films Bhojpuri"],
        business_summary=(
            "Bhojpuri film distribution and digital movie syndication company listed among the industry's main distributors."
        ),
        notable_credits_or_scale=(
            "Distributes and streams high-viewership Bhojpuri catalog films (incl. titles with 5M+ YouTube views) across "
            "regional theatrical and digital windows."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Bhojpuri_cinema",
        ],
        notes="Wikipedia-listed core Bhojpuri distributor.",
    ),

    # =========================================================================
    # 6. ODIA (OLLYWOOD — BHUBANESWAR / CUTTACK) [7]
    # =========================================================================
    rec(
        company_name="Tarang Cine Productions Private Limited",
        brand_or_dba="Tarang Cine Productions",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Movie Ecosystem (OTT, Ticketing, Talent & Financing)"],
        film_industries=["Odia (Ollywood)"],
        hq_city="Bhubaneswar, Odisha",
        parent_or_group="Odisha Television Network (Jagi Mangat Panda & Litisha Mangat Panda)",
        key_subsidiaries_or_brands=["Tarang TV", "TarangPlus (OTT)", "Alankar TV", "Tarang Music"],
        business_summary=(
            "Motion picture production and distribution arm of Odisha Television Network (incorporated Jan 2013, "
            "CIN U92100OR2013PTC016447; launched under Tarang Cine brand 2015), tightly integrated with Tarang TV, "
            "Alankar TV, and OTT platform TarangPlus."
        ),
        notable_credits_or_scale=(
            "Sister entity Tarang Broadcasting Co Ltd (CIN U64100DL2010PLC211649) reported FY25 revenue ₹109.48 Cr (net profit); "
            "Odisha Television Ltd FY25 revenue ₹90.1 Cr. Leading annual producer of Odia theatrical and TarangPlus premiere films."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Tarang_Cine_Productions",
            "https://www.zaubacorp.com/company/TARANG-CINE-PRODUCTIONS-PRIVATE-LIMITED/U92100OR2013PTC016447",
            "https://www.thecompanycheck.com/company/tarang-broadcasting-company-limited/U64100DL2010PLC211649",
            "https://en.wikipedia.org/wiki/List_of_Odia_films_of_2025",
        ],
        notes="CIN U92100OR2013PTC016447; Odisha's largest broadcast-integrated film studio.",
    ),
    rec(
        company_name="Sidharth TV Network",
        brand_or_dba="Sidharth Music / Sidharth Films (formerly Sarthak Music)",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Odia (Ollywood)"],
        hq_city="Bhubaneswar / Cuttack, Odisha",
        parent_or_group="Independent (Sitaram Agrawal & Namita Agrawal)",
        key_subsidiaries_or_brands=["Sidharth TV", "Sidharth Music", "Jay Jagannath TV", "91.9 Sidharth FM"],
        business_summary=(
            "Founded by Sitaram Agrawal (originally Sarthak Music / Sarthak Films), Sidharth TV Network is one of Odisha's "
            "largest film, music, and broadcast groups producing Odia blockbusters and operating TV, radio, and devotional channels."
        ),
        notable_credits_or_scale=(
            "Presented Bou Buttu Bhuta (2025, w/ Babushaan Films) — the highest-grossing Odia film of all time; "
            "legacy blockbusters include Abhimanyu (2009), Super Michhua (2015), Laila O Laila (2017), plus 2025 releases "
            "Chi Re Nani and Singhasan."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Sidharth_TV",
            "https://in.bookmyshow.com/person/sitaram-agrawal/2016436",
            "https://en.wikipedia.org/wiki/List_of_Odia_films_of_2025",
        ],
        notes="Sitaram Agrawal previously built Sarthak TV/Sarthak Music (acquired separately by Zee in earlier years) before launching Sidharth TV Network.",
    ),
    rec(
        company_name="Babushaan Films",
        brand_or_dba="Babushaan Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Odia (Ollywood)"],
        hq_city="Bhubaneswar, Odisha",
        parent_or_group="Independent (Babushaan Mohanty & Tripti Satpathy)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Star-led Odia film production company launched in 2017 by Ollywood superstar Babushaan Mohanty, championing "
            "folklore, family dramas, and pan-India distribution tie-ups for Odia cinema."
        ),
        notable_credits_or_scale=(
            "Produced Bou Buttu Bhuta (2025, w/ Sidharth Music) — all-time highest-grossing Odia film (~439% ROI reported); "
            "Phalguna Chaitra (2023, 3 Odisha State Film Awards); Malyagiri (2023); Navrup (2027, w/ Prelude Novel Ventures "
            "& Dharma Productions worldwide distribution)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Babushaan_Mohanty",
            "https://en.wikipedia.org/wiki/Phalguna_Chaitra",
            "https://in.bookmyshow.com/person/sitaram-agrawal/2016436",
        ],
        notes="Driving Odia cinema's highest-ever theatrical grosses and Dharma-distributed expansion.",
    ),
    rec(
        company_name="Amara Muzik Private Limited",
        brand_or_dba="Amara Studios / Amara Muzik Odia",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Odia (Ollywood)"],
        hq_city="Bhubaneswar, Odisha",
        parent_or_group="Independent (Naveen Bhandari)",
        key_subsidiaries_or_brands=["Amara Studios", "Amara Muzik Odia"],
        business_summary=(
            "Bhubaneswar-based Odia music label and film production studio (Amara Studios; inc. Apr 2015) active in theatrical feature "
            "production, music licensing, and global digital movie distribution."
        ),
        notable_credits_or_scale=(
            "Produces and distributes major Odia titles including DAMaN (National Award-winning film), Mal Mahu Jiban Mati, "
            "Katak: Sesha Ru Arambha, and June 2025 theatrical slate (co-prod w/ Shivaansh Productions & Sabyasachi Films)."
        ),
        website="",
        source_urls=[
            "https://orissadiary.com/amara-muziks-first-movie-star-sabyasachi-elina/",
            "https://en.wikipedia.org/wiki/List_of_Odia_films_of_2025",
        ],
        notes="Deferred to regional batch by Wave 2B music batch (#20) — unique single record here.",
    ),
    rec(
        company_name="Brajaraj Movies",
        brand_or_dba="Brajaraj Movies",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Odia (Ollywood)"],
        hq_city="Cuttack / Bhubaneswar, Odisha",
        parent_or_group="Nayak Family (founded by late Basanta Nayak)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Historic, prestigious Odia film production company founded by late Basanta Nayak, responsible for defining "
            "commercial Ollywood storytelling across the 1970s–2000s."
        ),
        notable_credits_or_scale=(
            "30+ Odia feature films on Indiancine.ma including iconic classic Nagafasa and multiple golden-era blockbusters."
        ),
        website="",
        source_urls=[
            "https://www.youtube.com/user/BrajarajMovies",
            "https://indiancine.ma/",
        ],
        notes="Legacy banner of Ollywood cinema.",
    ),
    rec(
        company_name="Kaustav Dreamwork Studios",
        brand_or_dba="Kaustav Dreamwork Studios",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Odia (Ollywood)"],
        hq_city="Bhubaneswar, Odisha",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Contemporary Odia feature film production studio active in Odisha's modern theatrical slate."
        ),
        notable_credits_or_scale=(
            "Credited studio on Wikipedia's List of Odia films of 2025 (March 2025 theatrical release)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Odia_films_of_2025",
        ],
        notes="Part of the post-DAMaN wave of new independent Odia studios.",
    ),
    rec(
        company_name="Aadya Jagdev Films",
        brand_or_dba="Aadya Jagdev Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Odia (Ollywood)"],
        hq_city="Bhubaneswar, Odisha",
        parent_or_group="Independent (Sakti Jagdev)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Odia feature film production banner founded by Sakti Jagdev, collaborating on award-winning family dramas."
        ),
        notable_credits_or_scale=(
            "Co-produced Phalguna Chaitra (May 2023, w/ Babushaan Films), winner of 3 awards at the 35th Odisha State Film Awards."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Phalguna_Chaitra",
            "https://en.wikipedia.org/wiki/Babushaan_Mohanty",
        ],
        notes="Active Odia family-drama producer.",
    ),

    # =========================================================================
    # 7. ASSAMESE & NORTHEAST INDIAN [11]
    # =========================================================================
    rec(
        company_name="Zeal Creations",
        brand_or_dba="Zeal Creations",
        primary_vertical="Film Production",
        secondary_verticals=["Animation & VFX"],
        film_industries=["Assamese (Jollywood)"],
        hq_city="Guwahati, Assam",
        parent_or_group="Independent (Shyamantak Gautam & Anupam Sarmah)",
        key_subsidiaries_or_brands=["Zeal Pixel Works (VFX)"],
        business_summary=(
            "Premier contemporary Assamese film production house (with in-house VFX arm Zeal Pixel Works), driving "
            "Assamese cinema's historic 2025 box-office surge past the ₹100 Cr annual industry mark."
        ),
        notable_credits_or_scale=(
            "Co-produced Roi Roi Binale (Oct 2025, ₹42–43.02 Cr WW — #1 all-time Assamese film, Zubeen Garg's final film, "
            "budget ₹5 Cr) and produced Bhaimon Da (May 2025, ₹14.31–15.31 Cr WW — #3 all-time Assamese film, budget ₹6 Cr)."
        ),
        website="https://zealcreations.in/",
        source_urls=[
            "https://en.wikipedia.org/wiki/Roi_Roi_Binale",
            "https://en.wikipedia.org/wiki/Bhaimon_Da",
            "https://en.wikipedia.org/wiki/Assamese_cinema",
            "https://zealcreations.in/projects/roi-roi-binale",
        ],
        notes="Dominant commercial powerhouse behind #1 and #3 highest-grossing Assamese films of all time.",
    ),
    rec(
        company_name="Eye Creation",
        brand_or_dba="Eye Creations",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Assamese (Jollywood)"],
        hq_city="Guwahati, Assam",
        parent_or_group="Independent (associated with Zubeen Garg & Garima Saikia Garg)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Assamese film and music production banner that co-produced Zubeen Garg's dream musical project Roi Roi Binale."
        ),
        notable_credits_or_scale=(
            "Co-produced Roi Roi Binale (Oct 2025, dir. Rajesh Bhuyan, ₹42–43.02 Cr WW — highest-grossing Assamese film "
            "in history, >438% ROI on ₹5 Cr budget)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Roi_Roi_Binale",
            "https://en.wikipedia.org/wiki/Assamese_cinema",
        ],
        notes="Co-production partner with Zeal Creations on Roi Roi Binale.",
    ),
    rec(
        company_name="Flying River Films",
        brand_or_dba="Flying River Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Assamese (Jollywood)", "Hindi (Bollywood)"],
        hq_city="Guwahati, Assam / Mumbai",
        parent_or_group="Independent (Rima Das)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Independent production company founded by Academy member and National Award-winning filmmaker Rima Das, "
            "taking naturalistic rural Assamese stories to top global A-list film festivals."
        ),
        notable_credits_or_scale=(
            "150+ festivals & 75+ awards. Village Rockstars (2017, Swarna Kamal National Award Best Feature & India's "
            "Official Oscar Entry), Bulbul Can Sing (2018, Berlinale Special Mention), Tora's Husband (2022, TIFF), "
            "Village Rockstars 2 (2024, Busan Kim Jiseok Award), Not A Hero (2026, Berlinale selection)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Village_Rockstars",
            "https://en.wikipedia.org/wiki/Bulbul_Can_Sing",
            "https://pro.festivalscope.com/film/bulbul-can-sing",
        ],
        notes="Globally celebrated independent Assamese studio.",
    ),
    rec(
        company_name="Metanormal Motion Pictures",
        brand_or_dba="Metanormal Motion Pictures",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Assamese (Jollywood)", "Hindi (Bollywood)"],
        hq_city="Guwahati, Assam",
        parent_or_group="Independent (Bhaskar Hazarika & Shyam Bora)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Founded in 2013 by writer-director Bhaskar Hazarika and producer Shyam Bora, Metanormal pioneered international "
            "festival-and-OTT pathways for independent Northeast Indian genre cinema."
        ),
        notable_credits_or_scale=(
            "Kothanodi (2015, 63rd National Award Best Assamese Film; first Assamese film globally licensed by Netflix), "
            "Aamis (2019, Tribeca premiere), Emuthi Puthi (2022, shot on iPhone, 70th National Award Best Assamese Film), "
            "Second Chance (2024, Karlovy Vary Proxima premiere)."
        ),
        website="https://www.metanormal.net/",
        source_urls=[
            "https://www.metanormal.net/",
            "https://en.wikipedia.org/wiki/Aamis",
            "https://www.arthousecinema.in/people/bhaskar-hazarika/",
        ],
        notes="2 National Film Awards; proved viable indie global-sales model from Assam.",
    ),
    rec(
        company_name="AM Television Private Limited",
        brand_or_dba="AM Television / Rengoni TV",
        primary_vertical="Film Distribution & Syndication",
        secondary_verticals=["Film Production"],
        film_industries=["Assamese (Jollywood)"],
        hq_city="Guwahati, Assam",
        parent_or_group="AM Television Group",
        key_subsidiaries_or_brands=["Rengoni TV (Assamese GEC)"],
        business_summary=(
            "Guwahati-based Assamese media, satellite broadcast (Rengoni TV, launched June 2013), and film distribution "
            "company listed among the main distributors of Assamese cinema."
        ),
        notable_credits_or_scale=(
            "Operates Rengoni TV (leading Assamese GEC) alongside major theatrical/TV distribution for Jollywood releases."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Assamese_cinema",
            "https://en.wikipedia.org/wiki/List_of_Assamese-language_television_channels",
        ],
        notes="Listed under Main distributors in Wikipedia's Assamese cinema infobox.",
    ),
    rec(
        company_name="Pride East Entertainments Private Limited",
        brand_or_dba="Pride East Entertainments",
        primary_vertical="Film Production",
        secondary_verticals=["Film Distribution & Syndication"],
        film_industries=["Assamese (Jollywood)", "Northeast Indian"],
        hq_city="Guwahati, Assam",
        parent_or_group="Pride East Group",
        key_subsidiaries_or_brands=["Rang TV", "Ramdhenu TV", "News Live", "North East Live"],
        business_summary=(
            "Major Guwahati-headquartered Northeast media conglomerate operating satellite TV channels (Rang TV, Ramdhenu TV, "
            "News Live, North East Live) and producing commercial Assamese feature films."
        ),
        notable_credits_or_scale=(
            "Produced Koka Deuta Nati Aru Hati 2 (Jul 2026, ₹6.56–7.10 Cr WW — #2 Assamese film of 2026 and #8 all-time "
            "highest-grossing Assamese film)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Assamese-language_television_channels",
            "https://en.wikipedia.org/wiki/Assamese_cinema",
            "https://globalwiki.in/Koka_Deuta_Nati_Aru_Hati_2_(2026_film)",
        ],
        notes="Registered at News Live Building, G.S. Road, Guwahati.",
    ),
    rec(
        company_name="Maniratna Entertainment",
        brand_or_dba="Moniratna Entertainment",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Assamese (Jollywood)"],
        hq_city="Guwahati, Assam",
        parent_or_group="Independent (Sailen Sarma)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Guwahati-based Assamese commercial film production banner founded by producer Sailen Sarma, backing action "
            "thrillers with pan-India diaspora releases."
        ),
        notable_credits_or_scale=(
            "Produced Sri Raghupati (Jun 2023, ₹13.81–15 Cr WW — #1 Assamese film of 2023 & #4 all-time Assamese grosser); "
            "announced Jatin Bora thriller Agnibaan (2024)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Assamese_cinema",
            "https://filminformation.com/featured/sri-raghupati-proves-to-be-biggest-assamese-blockbuster-29-june-2023/",
            "https://www.nktv.in/maniratna-entertainment-announces-agnibaan-starring-jatin-bora/",
        ],
        notes="Major commercial Jollywood producer.",
    ),
    rec(
        company_name="Goenka Enterprises",
        brand_or_dba="Goenka Enterprises",
        primary_vertical="Film Distribution & Syndication",
        secondary_verticals=[],
        film_industries=["Assamese (Jollywood)"],
        hq_city="Guwahati, Assam",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Dominant theatrical film distribution firm across Assam and Northeast India handling commercial Assamese blockbusters."
        ),
        notable_credits_or_scale=(
            "Distributed Ramdhenu, Mission China (2017), Kanchanjangha (2019), Ratnakar (2019), Dr. Bezbaruah 2 (2023), "
            "and Sri Raghupati (2023)."
        ),
        website="",
        source_urls=[
            "https://filminformation.com/featured/sri-raghupati-proves-to-be-biggest-assamese-blockbuster-29-june-2023/",
        ],
        notes="Key theatrical gatekeeper of Assam box office.",
    ),
    rec(
        company_name="Chitralekha Movietone",
        brand_or_dba="Chitralekha Movietone",
        trading_status="Defunct",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Assamese (Jollywood)"],
        hq_city="Tezpur / Bholaguri Tea Estate, Assam",
        parent_or_group="Legacy Banner (Jyoti Prasad Agarwala)",
        key_subsidiaries_or_brands=["Chitraban Studio (historic)"],
        business_summary=(
            "Historic pioneering banner established by poet-filmmaker Rupkonwar Jyoti Prasad Agarwala to produce and release "
            "Joymoti (10 March 1935), the first-ever Assamese feature film."
        ),
        notable_credits_or_scale=(
            "Joymoti (1935, budget ₹60,000), screened internationally in retrospectives including UCLA, Munich, Rome, "
            "and Northwestern University. Temporary studio Chitraban later passed to Assam Tea Corp (1978)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Joymoti_(1935_film)",
            "https://en.wikipedia.org/wiki/Assamese_cinema",
        ],
        notes="Defunct foundational studio of Assamese cinema (Jollywood).",
    ),
    rec(
        company_name="Kurbah Films",
        brand_or_dba="Kurbah Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Khasi", "Northeast Indian"],
        hq_city="Shillong, Meghalaya",
        parent_or_group="Independent (Pradip Kurbah)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Shillong-based Khasi-language film production company founded by multi-National-Award-winning director-producer "
            "Pradip Kurbah, putting Meghalaya's indigenous cinema on international competition stages."
        ),
        notable_credits_or_scale=(
            "Ri, Onaatah, and Ïewduh each won the National Film Award for Best Khasi Film; Ha Lyngkha Bneng (The Elysian Field, 2025) "
            "won Best Film and Best Director at the 47th Moscow International Film Festival (MIFF 2025)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Khasi_cinema",
            "https://theshillongtimes.com/2025/04/03/khasi-film-selected-for-moscow-intl-film-festival/",
            "https://ohmeghalaya.com/from-scenic-backdrop-to-shooting-destination-meghalaya-debuts-at-waves-film-bazaar/",
        ],
        notes="Flagship Khasi/Meghalaya international cinema house.",
    ),
    rec(
        company_name="Anna Films",
        brand_or_dba="Anna Films Shillong",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Garo", "Northeast Indian"],
        hq_city="Shillong / Garo Hills, Meghalaya",
        parent_or_group="Independent (Dominic Sangma)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Independent Meghalaya-based production company run by SRFTI alumnus Dominic Sangma, specializing in "
            "internationally co-produced Garo-language magic-realist cinema backed by global film funds (Hubert Bals, "
            "Visions Sud Est, Doha Film Institute)."
        ),
        notable_credits_or_scale=(
            "Ma.Ama (2018, 66th National Award Best Garo Film); Rapture (2023, National Award 2025; released across 100+ theatres "
            "in France via Capricci Cinema in May 2024); Veil of Dust (Busan Asian Project Market 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Dominic_Sangma",
            "https://meghalayamonitor.com/filmmaker-dominic-sangma-receives-national-award-for-rapture/",
            "https://www.productionlist.com/production/veil-of-dust",
        ],
        notes="Unique India-China-Europe co-production track record for Northeast Indian cinema.",
    ),

    # =========================================================================
    # 8. OTHER REGIONAL: MANIPURI, MIZO, HARYANVI, RAJASTHANI, TULU,
    #    KONKANI, MAITHILI, CHHATTISGARHI [14]
    # =========================================================================
    rec(
        company_name="Suitable Pictures",
        brand_or_dba="Suitable Pictures",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Manipuri (Meitei)", "Malayalam (Mollywood)", "Hindi (Bollywood)"],
        hq_city="Mumbai, Maharashtra",
        parent_or_group="Independent (Alan McAlex)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Mumbai-based independent film and series production house backing regional Indian festival and global-award "
            "contenders, notably co-producing Manipuri cinema's historic BAFTA 2026 winner Boong."
        ),
        notable_credits_or_scale=(
            "Co-produced Boong (Manipuri, w/ Excel Entertainment & Chalkboard Entertainment LLP), winner of Best Children's "
            "& Family Film at the 79th EE BAFTA Film Awards (Feb 2026 — first Indian film to win the category); also Poacher (2024)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Boong",
            "https://www.hollywoodreporterindia.com/features/insight/bafta-2026-boong-wins-best-childrens-and-family-film-becomes-first-indian-winner",
            "https://revolution.film/behind-the-lens/production-companies/india/suitable-pictures",
        ],
        notes="Co-producers Excel Entertainment and Chalkboard Entertainment LLP are already in unlisted_bollywood_national.json.",
    ),
    rec(
        company_name="Leitlang Pictures",
        brand_or_dba="Leitlang Pictures Production",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Mizo", "Northeast Indian"],
        hq_city="Lunglei / Aizawl, Mizoram",
        parent_or_group="Independent (Mapuia Chawngthu)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Mizoram's leading independent Mizo-language film and video production house led by filmmaker Mapuia Chawngthu, "
            "distributing exclusively across Mizo theatrical circuits and OTT platform Lersia Play."
        ),
        notable_credits_or_scale=(
            "Credits include Khawnglung Run (2012), Lungdumtu (2015), Ambush (A war story) (Oct 2023, Lersia Play — "
            "critically acclaimed Mizo/Hindi insurgency drama), Hremhmun Shortcut (Jun 2024), and Blackmail (2024)."
        ),
        website="",
        source_urls=[
            "https://dipr.mizoram.gov.in/post/art-culture-minister-in-khawnglung-run-film-a-tlangzarh",
            "https://www.roundtableindia.co.in/beyond-silence-and-erasure-a-review-of-the-mizo-film-ambush-a-war-story-and-the-media-in-india/",
            "https://www.exploremizoram.com/2024/05/hremhmun-shortcut-film-june-1-zanah.html",
        ],
        notes="Flagship Mizo cinema production house.",
    ),
    rec(
        company_name="Stage Technologies Private Limited",
        brand_or_dba="STAGE / STAGE OTT",
        primary_vertical="Movie Ecosystem (OTT, Ticketing, Talent & Financing)",
        secondary_verticals=["Film Production"],
        film_industries=["Haryanvi", "Rajasthani", "Bhojpuri", "Gujarati (Dhollywood)"],
        hq_city="Indore / Rohtak (Noida operations)",
        parent_or_group="Independent (VC-backed: Goodwater Capital, Blume Ventures)",
        key_subsidiaries_or_brands=["STAGE Haryanvi", "STAGE Rajasthani", "STAGE Bhojpuri", "STAGE Gujarati"],
        business_summary=(
            "Founded in 2019 by Vinay Singhal (CEO), Shashank Vaishnav (CTO), and Parveen Singhal, STAGE is India's "
            "fastest-growing dialect-based OTT platform commissioning and producing original films, web series, and folk "
            "entertainment in Haryanvi, Rajasthani, Bhojpuri (2024), and Gujarati."
        ),
        notable_credits_or_scale=(
            "Raised $12.5M Series B in March 2025 led by Goodwater Capital and Blume Ventures. Reported 4.4M paying subscriber "
            "households, 20M+ installs, and ₹180 Cr (~$22M) ARR in early 2025 (+289% revenue growth in 2024). "
            "2026 originals include Naate (Rajasthani) and Khejdi (Haryanvi)."
        ),
        website="",
        source_urls=[
            "https://thetechportal.com/2025/03/21/stage-secures-12-5mn-in-series-b-funding-led-by-goodwater-capital-and-blume-ventures/",
            "https://www.thestreaminglab.com/p/depth-beats-breadth-regional-ott",
            "https://en.wikipedia.org/wiki/Over-the-top_media_services_in_India",
            "https://indiantelevision.com/iworld/rajasthani-film-naate-based-on-the-naata-tradition-of-south-rajasthan-on-stage/",
        ],
        notes="Deferred to regional batch by Wave 2B OTT/music batch (#20) — unique single record here; unrelated to Stage 5 Productions (Wave 2A).",
    ),
    rec(
        company_name="Soul of Desert Productions",
        brand_or_dba="Soul of Desert Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Rajasthani"],
        hq_city="Jaipur, Rajasthan",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Rajasthani film production company taking Thar Desert-rooted narratives to pan-India theatrical release."
        ),
        notable_credits_or_scale=(
            "Produced Dhood (SandStorm) (Oct 2026, dir. Anand Singh Chouhan, starring Yashpal Sharma), billed as the "
            "first Rajasthani film with a pan-India theatrical release."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Dhood",
        ],
        notes="Landmark 2026 pan-India release milestone for Rajasthani cinema.",
    ),
    rec(
        company_name="Studio Ainak",
        brand_or_dba="Studio Ainak",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Rajasthani"],
        hq_city="Rajasthan / Mumbai",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Film production banner collaborating on contemporary theatrical Rajasthani cinema."
        ),
        notable_credits_or_scale=(
            "Co-produced Dhood (SandStorm) (Oct 2026, Rajasthani psychological thriller — first pan-India Rajasthani theatrical release)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Dhood",
        ],
        notes="Co-producer with Soul of Desert Productions.",
    ),
    rec(
        company_name="Aruneel Films",
        brand_or_dba="Aruneel Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Rajasthani"],
        hq_city="Jaipur / Mumbai",
        parent_or_group="Independent (Neelu Vaghela)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Rajasthani film production house owned by veteran Rajasthani cinema star and TV actor Neelu Vaghela."
        ),
        notable_credits_or_scale=(
            "Produced commercial Rajasthani feature films catering to regional theatrical audiences across Rajasthan."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Neelu_Vaghela",
        ],
        notes="Recognized actor-led Rajasthani film banner.",
    ),
    rec(
        company_name="Shoolin Films",
        brand_or_dba="Shoolin Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Tulu (Coastalwood)", "Kannada (Sandalwood)"],
        hq_city="Mangaluru, Karnataka",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Mangaluru-based Tulu and Kannada bilingual film production banner driving Coastalwood's modern commercial scale."
        ),
        notable_credits_or_scale=(
            "Co-produced Jai (Nov 2025, Tulu-Kannada bilingual dir. Roopesh Shetty, Suniel Shetty Tulu debut cameo; "
            "celebrated 100-day theatrical run) and upcoming BRO: Big Risk Only (2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Jai_(2025_film)",
            "https://www.tulucinema.com/tag/roopesh-shetty/",
        ],
        notes="Partnered with Mugrody Productions and RS Cinemas on Jai (2025).",
    ),
    rec(
        company_name="Mugrody Productions",
        brand_or_dba="Mugrody Productions / Mugrody Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Tulu (Coastalwood)", "Kannada (Sandalwood)"],
        hq_city="Mangaluru, Karnataka",
        parent_or_group="Independent",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Coastal Karnataka film production banner backing Tulu and Kannada commercial theatrical releases."
        ),
        notable_credits_or_scale=(
            "Co-produced Jai (Nov 2025, 100-day run) and follow-up Tulu feature BRO: Big Risk Only (announced May 2026)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Jai_(2025_film)",
        ],
        notes="Key commercial producer in contemporary Tulu cinema.",
    ),
    rec(
        company_name="Jayakirana Films",
        brand_or_dba="Jayakirana Films",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Tulu (Coastalwood)"],
        hq_city="Mangaluru, Karnataka",
        parent_or_group="Independent (Prakash Pandeshwar)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Tulu-language comedy film production banner founded by filmmaker-producer Prakash Pandeshwar in Mangaluru."
        ),
        notable_credits_or_scale=(
            "Produced hit Tulu comedy Dabak Daba Aisa (2016) starring Devadas Kapikad, Naveen D. Padil, and Bhojaraj Vamanjoor."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Dabak_Daba_Aisa",
        ],
        notes="Classic Coastalwood comedy banner.",
    ),
    rec(
        company_name="Bolli Movies",
        brand_or_dba="Bolli Movies",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Tulu (Coastalwood)"],
        hq_city="Mangaluru, Karnataka",
        parent_or_group="Kapikad Family (Devadas Kapikad & Sharmila D. Kapikad)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Mangaluru-based Tulu production banner associated with Tulu theatre-and-cinema veteran Devadas Kapikad "
            "and producer Sharmila Kapikad."
        ),
        notable_credits_or_scale=(
            "Produced popular Tulu commercial hits including Chandi Kori (2015) and Barsa (2016)."
        ),
        website="",
        source_urls=[
            "https://www.tulucinema.com/devdas-kapikads-barsa-released/",
        ],
        notes="Family-led stalwart banner of Tulu cinema.",
    ),
    rec(
        company_name="Go Goa Gollywood Productions",
        brand_or_dba="Go Goa Gollywood Productions",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=[],
        film_industries=["Konkani"],
        hq_city="Goa / Mumbai",
        parent_or_group="Independent (Swapnil Shetkar & Madhav Gad)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Konkani film production banner founded by writer-director Swapnil Shetkar and Madhav Gad, pioneering "
            "alternative community-hall and extended theatrical runs in Goa."
        ),
        notable_credits_or_scale=(
            "Home Sweet Home (Dec 2014) ran 101 days initially and surpassed 1,000 theatrical screenings across Goa by "
            "Dec 2016 — becoming Konkani cinema's highest-grossing theatrical franchise; followed by Home Sweet Home 2 (Dec 2015)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Home_Sweet_Home_(2014_film)",
            "https://en.wikipedia.org/wiki/Home_Sweet_Home_2",
            "https://scroll.in/reel/805738/konkani-filmmakers-are-buying-themselves-a-dream-run-by-going-beyond-the-multiplex",
        ],
        notes="Redefined commercial distribution economics for modern Konkani cinema.",
    ),
    rec(
        company_name="Rajendra Talak Creations",
        brand_or_dba="Rajendra Talak Creations",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Konkani", "Marathi"],
        hq_city="Panaji / Margao, Goa",
        parent_or_group="Independent (Rajendra Talak)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Goa-based Konkani and Marathi production banner founded by prolific Konkani filmmaker and former ESG "
            "Vice-Chairman Rajendra Talak."
        ),
        notable_credits_or_scale=(
            "Produced landmark modern Konkani titles including Aleesha (2004), Antarnad (2006), Saavariyaa.com (2008), "
            "and bilingual Konkani-Marathi thriller Miranda House."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/List_of_Konkani-language_films",
            "https://gogoanow.com/goa-theatre-news/",
        ],
        notes="Key institutional voice of Goan/Konkani cinema (featured speaker at IFFI 2026).",
    ),
    rec(
        company_name="Champaran Talkies Private Limited",
        brand_or_dba="Champaran Talkies / Bejod",
        primary_vertical="Film Production",
        secondary_verticals=["Movie Ecosystem (OTT, Ticketing, Talent & Financing)"],
        film_industries=["Maithili", "Bhojpuri", "Magahi"],
        hq_city="Mumbai, Maharashtra (origin: Patna, Bihar)",
        parent_or_group="Independent (Nitin Neera Chandra & Neetu Chandra)",
        key_subsidiaries_or_brands=["Bejod (regional OTT & YouTube platform)"],
        business_summary=(
            "Started in 2008 by brother-sister duo Nitin Neera Chandra and actress-producer Neetu Chandra, Champaran Talkies "
            "produces National Award-winning Maithili, Bhojpuri, and Magahi cinema, documentaries, and ads, distributed via "
            "its own regional OTT platform Bejod."
        ),
        notable_credits_or_scale=(
            "Produced Mithila Makhaan (2016) — the first-ever Maithili film to win a National Film Award (Best Maithili Film); "
            "also Bida / Maldah (2024–2026), ad films for Tata Tea/HDFC/Philips/JBL, and Abu Dhabi division."
        ),
        website="https://www.bejod.in/",
        source_urls=[
            "https://www.bejod.in/about-us",
            "https://en.wikipedia.org/wiki/Maithili_cinema",
        ],
        notes="Flagship Maithili/Magahi studio + dedicated Bejod OTT platform.",
    ),
    rec(
        company_name="Satish Jain Productions",
        brand_or_dba="Satish Jain Productions",
        primary_vertical="Film Production",
        secondary_verticals=[],
        film_industries=["Chhattisgarhi (Chhollywood)"],
        hq_city="Raipur, Chhattisgarh",
        parent_or_group="Independent (Satish Jain)",
        key_subsidiaries_or_brands=[],
        business_summary=(
            "Flagship Chhattisgarhi film production banner led by writer-director-producer Satish Jain, widely credited "
            "with spearheading the modern Chhollywood theatrical revival."
        ),
        notable_credits_or_scale=(
            "Directed/produced Mor Chhainha Bhuinya (2000 silver jubilee classic), Mor Chhainha Bhuinya 2 (May 2024), "
            "Mor Chhainha Bhuinya 3 (May 2025), Has Jhan Pagli Fas Jabe (2019), and Le Suru Hoge Maya Ke Kahani (2023)."
        ),
        website="",
        source_urls=[
            "https://en.wikipedia.org/wiki/Mor_Chhainha_Bhuinya_3",
            "https://en.everybodywiki.com/Mor_Chhainha_Bhuinya_2",
            "https://www.cgchartbusters.com/artist/satish-jain",
        ],
        notes="Most iconic franchise banner in Chhattisgarhi cinema.",
    ),
    rec(
        company_name="Sundrani Video World",
        brand_or_dba="Sundrani Films / Video World Raipur",
        primary_vertical="Film Production & Distribution",
        secondary_verticals=["Film Music & Audio Rights"],
        film_industries=["Chhattisgarhi (Chhollywood)"],
        hq_city="Raipur, Chhattisgarh",
        parent_or_group="Sundrani Family (Lakhi & Radhakishan Sundrani)",
        key_subsidiaries_or_brands=["Sundrani Studio", "Video World Raipur"],
        business_summary=(
            "Raipur-based Chhattisgarhi film production, music-label, and digital distribution house operating studios "
            "and high-reach YouTube movie/song networks across Chhattisgarh."
        ),
        notable_credits_or_scale=(
            "Produced/distributed I Love You Too, Mor Jodidaar 2, Mai Raja Tai Mor Rani (2026), and thousands of Chhattisgarhi "
            "folk and film music titles."
        ),
        website="http://www.sundrani.co.in/",
        source_urls=[
            "https://www.youtube.com/watch?v=4Bcb-bvRMec",
            "https://www.youtube.com/watch?v=ecQumwHm7g4",
        ],
        notes="One of the largest legacy audio-visual distribution networks in Chhollywood.",
    ),
]

excluded_candidates = [
    {"name": "JOJO Limited", "reason": "Already covered in Wave 1 listed batch (BSE: 531910; listed Gujarati OTT/studios)."},
    {"name": "City Pulse Multiventures Limited", "reason": "Already covered in Wave 1 listed batch (BSE: 542727; Gujarati WOWPLEX)."},
    {"name": "P. B. Films Limited", "reason": "Already covered in Wave 1 listed batch (BSE: 539352; Bengali/Hindi)."},
    {"name": "Baweja Studios Limited", "reason": "Already covered in Wave 1 listed batch (NSE: BAWEJA; Hindi/Punjabi)."},
    {"name": "SOBO Films Holding Limited", "reason": "Already covered in Wave 1 listed batch (BSE: 545064; Hindi/Marathi)."},
    {"name": "Panorama Studios International Limited", "reason": "Already covered in Wave 1 listed batch (NSE: PANORAMA / BSE: 539469; Marathi/Gujarati/Hindi)."},
    {"name": "Zee Studios (Zee Entertainment Enterprises Ltd)", "reason": "Listed parent conglomerate in Wave 1 (NSE: ZEEL / BSE: 505537)."},
    {"name": "Jio Studios (Reliance Industries Ltd)", "reason": "Listed parent conglomerate in Wave 1 (NSE: RELIANCE / BSE: 500325)."},
    {"name": "Saregama India Limited (Yoodlee Films / Hum Bhojpuri)", "reason": "Listed in Wave 1 (NSE: SAREGAMA / BSE: 532163)."},
    {"name": "Chalkboard Entertainment LLP", "reason": "Already in Wave 2A unlisted_bollywood_national.json (co-producer of Manipuri BAFTA winner Boong)."},
    {"name": "Excel Entertainment Private Limited", "reason": "Already in Wave 2A unlisted_bollywood_national.json (co-producer of Boong)."},
    {"name": "Mumbai Film Company", "reason": "Already in Wave 2A unlisted_bollywood_national.json (Raja Shivaji 2026, Lai Bhaari)."},
    {"name": "Purple Pebble Pictures", "reason": "Already in Wave 2A unlisted_bollywood_national.json (Marathi/regional producer)."},
    {"name": "Dashami Studioz LLP", "reason": "Already in Wave 2A unlisted_bollywood_national.json (Marathi/Hindi)."},
    {"name": "Platoon One Films", "reason": "Already in Wave 2A unlisted_bollywood_national.json (Toh Ti Ani Fuji 2026 Marathi)."},
    {"name": "V Shantaram Productions Private Limited", "reason": "Already in Wave 2A unlisted_bollywood_national.json (Rajkamal Kalamandir / Marathi-Hindi)."},
    {"name": "Anand Pandit Motion Pictures LLP", "reason": "Already in Wave 2A unlisted_bollywood_national.json (co-producer of Chaniya Toli, 3 Ekka)."},
    {"name": "Coconut Motion Pictures", "reason": "Already in Wave 2A unlisted_bollywood_national.json (Bachu Ni Benpani 2025 Gujarati)."},
    {"name": "B4U Broadband (India) Private Limited", "reason": "Already in Wave 2A unlisted_bollywood_national.json (B4U Motion Pictures / Bhojpuri)."},
    {"name": "Hardik Gajjar Films", "reason": "Already in Wave 2A unlisted_bollywood_national.json (Gujarati/Hindi)."},
    {"name": "Shyam Benegal Sahyadri Films", "reason": "Already in Wave 2A unlisted_bollywood_national.json."},
    {"name": "Colour Yellow Media Entertainment LLP", "reason": "Already in Wave 2A unlisted_bollywood_national.json (co-producer of Fussclass Dabhade)."},
    {"name": "Ultra Media & Entertainment Private Limited", "reason": "Already in Wave 2A unlisted_bollywood_national.json (Marathi Bhagubai 2026)."},
    {"name": "Speed Records / Saga Music / White Hill Music / Worldwide Records / Veena Music", "reason": "Primary music labels — deferred to Wave 2B music/audio/OTT batch to avoid duplication (film-production arms of White Hill Studios and SRK Music are captured here)."},
    {"name": "Kalinga Studios (OFDC / Odisha Govt)", "reason": "State government-owned studio entity (not a private commercial movie company)."},
    {"name": "ASFFDC (Assam State Film Finance & Development Corp)", "reason": "State government film financing/distribution body (excluded as PSU/govt agency)."},
    {"name": "Jaipur/Kolkata/Mumbai duplicate homonyms (e.g., Shadow Films Pvt Ltd Mumbai)", "reason": "Distinct from Kolkata M/S Shadow Films partnership credited on Bengali Byomkesh/Feluda titles."},
]

payload = {
    "worker": "unlisted-regional",
    "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "companies": companies,
    "excluded_candidates": excluded_candidates,
}

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2, ensure_ascii=False)

print(f"Wrote {len(companies)} companies and {len(excluded_candidates)} excluded_candidates to {OUTPUT_PATH}")
