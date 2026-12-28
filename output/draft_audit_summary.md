# Draft Merge & Automated Audit Summary

- **Discovery batches merged**: 10
- **Raw company records**: 912
- **Exact/Ticker duplicates merged**: 3
- **Unique companies in `draft_merged.json`**: **909**
- **Excluded candidates logged**: 370

## Batch Counts
| Batch File | Worker | Companies | Excluded |
|---|---|---:|---:|
| `listed_bse_microcap_legacy.json` | listed-bse-legacy | 49 | 28 |
| `listed_mainboard_core.json` | listed-mainboard-core | 22 | 46 |
| `listed_parents_conglomerates.json` | listed-parents | 6 | 60 |
| `listed_sme_recent_ipos.json` | listed-sme-recent-ipos | 17 | 39 |
| `unlisted_bollywood_national.json` | unlisted-bollywood | 222 | 57 |
| `unlisted_exhibition_music_post_foreign.json` | unlisted-exh-music-post | 130 | 44 |
| `unlisted_malayalam_kannada.json` | unlisted-mal-kannada | 98 | 29 |
| `unlisted_regional_cinema.json` | unlisted-regional | 120 | 27 |
| `unlisted_telugu_tamil.json` | unlisted-telugu-tamil | 140 | 19 |
| `unlisted_vfx_animation.json` | unlisted-vfx-animation | 108 | 21 |

## Counts by Listing Tier
| Tier | Count |
|---|---:|
| `1_pure_play_mainboard` | 43 |
| `2_pure_play_sme` | 19 |
| `3_listed_parent_conglomerate` | 6 |
| `4_listed_suspended_delisted_insolvent` | 23 |
| `5_unlisted_indian` | 776 |
| `6_foreign_listed_indian_subsidiary` | 42 |

## Counts by Primary Vertical
| Vertical | Count |
|---|---:|
| Film Production | 434 |
| Film Production & Distribution | 165 |
| Animation & VFX | 114 |
| Film Exhibition (Multiplexes & Cinemas) | 51 |
| Film Music & Audio Rights | 37 |
| Film Distribution & Syndication | 37 |
| Movie Ecosystem (OTT, Ticketing, Talent & Financing) | 29 |
| Post-Production, Labs & Studio Facilities | 27 |
| Digital Cinema & Film Technology | 15 |

## Counts by Trading Status
| Status | Count |
|---|---:|
| Unlisted | 770 |
| Active | 68 |
| Defunct | 18 |
| Acquired | 16 |
| Delisted | 11 |
| Insolvent/CIRP | 9 |
| Merged | 9 |
| Suspended | 8 |

## Exact/Ticker Deduplications Applied (3)
- `bse_code=542654`: kept **V R Films & Studios Limited (1_pure_play_mainboard, listed_sme_recent_ipos.json)**, dropped V R Films & Studios Limited (1_pure_play_mainboard, listed_bse_microcap_legacy.json)
- `bse_code=535647`: kept **SDC Techmedia Limited (2_pure_play_sme, listed_sme_recent_ipos.json)**, dropped SDC Techmedia Limited (2_pure_play_sme, listed_bse_microcap_legacy.json)
- `bse_code=539352`: kept **P. B. Films Limited (2_pure_play_sme, listed_sme_recent_ipos.json)**, dropped P. B. Films Limited (2_pure_play_sme, listed_bse_microcap_legacy.json)

## Potential Fuzzy Duplicates for Wave 3 Review (21)
- `[exact_stripped 1.0]` **broadway**: Broadway Cinemas (Coimbatore) [5_unlisted_indian|unlisted_exhibition_music_post_foreign.json|Coimbatore, Tamil Nadu] **vs** Broadway Cinema (HDIL) [5_unlisted_indian|unlisted_exhibition_music_post_foreign.json|Mumbai, Maharashtra]
- `[exact_stripped 1.0]` **kleem**: Kleem Productions [5_unlisted_indian|unlisted_bollywood_national.json|Mumbai, Maharashtra] **vs** Kleem Productions LLP [5_unlisted_indian|unlisted_malayalam_kannada.json|Mumbai]
- `[exact_stripped 1.0]` **moving**: Moving Picture Company (India) Limited [4_listed_suspended_delisted_insolvent|listed_bse_microcap_legacy.json|New Delhi] **vs** Moving Media Entertainment Limited [2_pure_play_sme|listed_sme_recent_ipos.json|Mumbai, Maharashtra]
- `[exact_stripped 1.0]` **moving**: Moving Picture Company (India) Limited [4_listed_suspended_delisted_insolvent|listed_bse_microcap_legacy.json|New Delhi] **vs** Moving Picture Company India (MPC India) [6_foreign_listed_indian_subsidiary|unlisted_vfx_animation.json|Bengaluru, Karnataka]
- `[exact_stripped 1.0]` **moving**: Moving Media Entertainment Limited [2_pure_play_sme|listed_sme_recent_ipos.json|Mumbai, Maharashtra] **vs** Moving Picture Company India (MPC India) [6_foreign_listed_indian_subsidiary|unlisted_vfx_animation.json|Bengaluru, Karnataka]
- `[exact_stripped 1.0]` **prasad**: Prasad Productions Private Limited [5_unlisted_indian|unlisted_bollywood_national.json|Mumbai, Maharashtra] **vs** Prasad Media Corporation Private Limited [5_unlisted_indian|unlisted_exhibition_music_post_foreign.json|Hyderabad, Telangana]
- `[exact_stripped 1.0]` **prasad**: Prasad Productions Private Limited [5_unlisted_indian|unlisted_bollywood_national.json|Mumbai, Maharashtra] **vs** Prasad Corporation Private Limited [5_unlisted_indian|unlisted_exhibition_music_post_foreign.json|Chennai, Tamil Nadu]
- `[exact_stripped 1.0]` **prasad**: Prasad Media Corporation Private Limited [5_unlisted_indian|unlisted_exhibition_music_post_foreign.json|Hyderabad, Telangana] **vs** Prasad Corporation Private Limited [5_unlisted_indian|unlisted_exhibition_music_post_foreign.json|Chennai, Tamil Nadu]
- `[exact_stripped 1.0]` **reliance**: Reliance Entertainment Studios Private Limited [5_unlisted_indian|unlisted_bollywood_national.json|Mumbai, Maharashtra] **vs** Reliance Animation Studios Private Limited [5_unlisted_indian|unlisted_vfx_animation.json|Pune, Maharashtra]
- `[exact_stripped 1.0]` **rupam**: Rupam Pictures Private Limited [5_unlisted_indian|unlisted_bollywood_national.json|Mumbai, Maharashtra] **vs** Rupam Entertainment Private Limited [5_unlisted_indian|unlisted_regional_cinema.json|Ahmedabad, Gujarat]
- `[exact_stripped 1.0]` **sony**: Sony India Private Limited (Digital Cinema Projection Division) [6_foreign_listed_indian_subsidiary|unlisted_exhibition_music_post_foreign.json|New Delhi, Delhi] **vs** Sony Music Entertainment India Private Limited [6_foreign_listed_indian_subsidiary|unlisted_exhibition_music_post_foreign.json|Mumbai, Maharashtra]
- `[exact_stripped 1.0]` **sony**: Sony India Private Limited (Digital Cinema Projection Division) [6_foreign_listed_indian_subsidiary|unlisted_exhibition_music_post_foreign.json|New Delhi, Delhi] **vs** Sony Pictures Films India Private Limited [6_foreign_listed_indian_subsidiary|unlisted_exhibition_music_post_foreign.json|Mumbai, Maharashtra]
- `[exact_stripped 1.0]` **sony**: Sony Music Entertainment India Private Limited [6_foreign_listed_indian_subsidiary|unlisted_exhibition_music_post_foreign.json|Mumbai, Maharashtra] **vs** Sony Pictures Films India Private Limited [6_foreign_listed_indian_subsidiary|unlisted_exhibition_music_post_foreign.json|Mumbai, Maharashtra]
- `[exact_stripped 1.0]` **tips**: Tips Music Limited [1_pure_play_mainboard|listed_mainboard_core.json|Mumbai] **vs** Tips Films Limited [1_pure_play_mainboard|listed_mainboard_core.json|Mumbai]
- `[exact_stripped 1.0]` **universal**: Universal Music India Private Limited [6_foreign_listed_indian_subsidiary|unlisted_exhibition_music_post_foreign.json|Mumbai, Maharashtra] **vs** Universal Pictures India (NBCUniversal) [6_foreign_listed_indian_subsidiary|unlisted_exhibition_music_post_foreign.json|Mumbai, Maharashtra]
- `[exact_stripped 1.0]` **vision**: Vision Cinemas Limited [1_pure_play_mainboard|listed_bse_microcap_legacy.json|Bengaluru] **vs** Vision Corporation Limited [1_pure_play_mainboard|listed_bse_microcap_legacy.json|Mumbai]
- `[sequence_match 0.957]` **red chillies ~ redchillies**: Red Chillies Entertainments Private Limited [5_unlisted_indian|unlisted_bollywood_national.json|Mumbai, Maharashtra] **vs** Redchillies.vfx [5_unlisted_indian|unlisted_vfx_animation.json|Mumbai, Maharashtra]
- `[sequence_match 0.947]` **grassroot ~ grass root**: Grassroot Entertainment Private Limited [5_unlisted_indian|unlisted_regional_cinema.json|Kolkata, West Bengal] **vs** Grass Root Film Company [5_unlisted_indian|unlisted_telugu_tamil.json|Chennai]
- `[sequence_match 0.923]` **chalk n cheese ~ chalk cheese**: Chalk N Cheese Films Production LLP [5_unlisted_indian|unlisted_bollywood_national.json|Mumbai, Maharashtra] **vs** Chalk and Cheese Films [5_unlisted_indian|unlisted_regional_cinema.json|Mumbai, Maharashtra]
- `[sequence_match 0.909]` **sri venkateswara ~ sree venkateswara**: Sri Venkateswara Creations [5_unlisted_indian|unlisted_telugu_tamil.json|Hyderabad] **vs** Sree Venkateswara Cinemas LLP [5_unlisted_indian|unlisted_telugu_tamil.json|Hyderabad]
- `[sequence_match 0.889]` **bhansali ~ bhanushali**: Bhansali Productions Private Limited [5_unlisted_indian|unlisted_bollywood_national.json|Mumbai, Maharashtra] **vs** Bhanushali Studios Limited [5_unlisted_indian|unlisted_bollywood_national.json|Mumbai, Maharashtra]

## Listed (Tier 1–3) Missing Key Fields (36)
- Landmarc Leisure Corporation Limited (`1_pure_play_mainboard`, NSE:``, BSE:`532275`) missing: `isin`
- G V Films Limited (`1_pure_play_mainboard`, NSE:``, BSE:`523277`) missing: `isin`
- Picturehouse Media Limited (`1_pure_play_mainboard`, NSE:``, BSE:`532355`) missing: `isin`
- Thinkink Picturez Limited (`1_pure_play_mainboard`, NSE:``, BSE:`539310`) missing: `isin`
- Mediaone Global Entertainment Limited (`1_pure_play_mainboard`, NSE:``, BSE:`503685`) missing: `isin`
- Shalimar Productions Limited (`1_pure_play_mainboard`, NSE:``, BSE:`512499`) missing: `isin`
- Starbeam Ventures Limited (`1_pure_play_mainboard`, NSE:``, BSE:`539175`) missing: `isin`
- JMD Ventures Limited (`1_pure_play_mainboard`, NSE:``, BSE:`511092`) missing: `isin`
- Colorchips New Media Limited (`1_pure_play_mainboard`, NSE:``, BSE:`540023`) missing: `isin`
- Orient Tradelink Limited (`1_pure_play_mainboard`, NSE:``, BSE:`531512`) missing: `isin`
- Filmcity Media Limited (`1_pure_play_mainboard`, NSE:``, BSE:`531486`) missing: `isin`
- Padmalaya Telefilms Limited (`1_pure_play_mainboard`, NSE:``, BSE:`532350`) missing: `isin`
- Interworld Digital Limited (`1_pure_play_mainboard`, NSE:``, BSE:`532072`) missing: `isin`
- BGIL Films & Technologies Limited (`1_pure_play_mainboard`, NSE:``, BSE:`511664`) missing: `isin`
- Vision Cinemas Limited (`1_pure_play_mainboard`, NSE:``, BSE:`526441`) missing: `isin`
- Vision Corporation Limited (`1_pure_play_mainboard`, NSE:``, BSE:`531668`) missing: `isin`
- BMB Music & Magnetics Limited (`1_pure_play_mainboard`, NSE:``, BSE:`531420`) missing: `isin`
- Universal Arts Limited (`1_pure_play_mainboard`, NSE:``, BSE:`532378`) missing: `isin`
- 52 Weeks Entertainment Limited (`1_pure_play_mainboard`, NSE:``, BSE:`531925`) missing: `isin`
- City Pulse Multiventures Limited (`2_pure_play_sme`, NSE:``, BSE:`542727`) missing: `isin`
- Sungold Media & Entertainment Limited (`2_pure_play_sme`, NSE:``, BSE:`541799`) missing: `isin`
- Zinema Media & Entertainment Limited (`2_pure_play_sme`, NSE:``, BSE:`538579`) missing: `isin`
- CRESTO TECHNO LIMITED (`1_pure_play_mainboard`, NSE:`CRESTO`, BSE:``) missing: `bse_code`
- Connplex Cinemas Limited (`2_pure_play_sme`, NSE:`CONNPLEX`, BSE:``) missing: `bse_code`
- Optimystix Entertainment India Limited (`2_pure_play_sme`, NSE:`OPTIMYSTIX`, BSE:``) missing: `bse_code`
- Basilic Fly Studio Limited (`2_pure_play_sme`, NSE:`BASILIC`, BSE:``) missing: `bse_code`
- Phantom Digital Effects Limited (`2_pure_play_sme`, NSE:`PHANTOMFX`, BSE:``) missing: `bse_code`
- Vels Film International Limited (`2_pure_play_sme`, NSE:`VELS`, BSE:``) missing: `bse_code`
- Pulz Electronics Limited (`2_pure_play_sme`, NSE:`PULZ`, BSE:``) missing: `bse_code`
- Moving Media Entertainment Limited (`2_pure_play_sme`, NSE:`MMEL`, BSE:``) missing: `bse_code`
- Digikore Studios Limited (`2_pure_play_sme`, NSE:`DIGIKORE`, BSE:``) missing: `bse_code`
- Studio LSD Limited (`2_pure_play_sme`, NSE:`STUDIOLSD`, BSE:``) missing: `bse_code`
- Baweja Studios Limited (`2_pure_play_sme`, NSE:`BAWEJA`, BSE:``) missing: `bse_code`
- Identical Brains Studios Limited (`2_pure_play_sme`, NSE:`IDENTICAL`, BSE:``) missing: `bse_code`
- Inspire Films Limited (`2_pure_play_sme`, NSE:`INSPIRE`, BSE:``) missing: `bse_code`
- Picturepost Studios Limited (`2_pure_play_sme`, NSE:`PPSL`, BSE:``) missing: `bse_code`

## Screener.in Reconciliation (122 Unique Companies Across 5 Categories)
- Included: **59**
- Excluded: **53**
- Unaccounted: **10**

### Unaccounted Screener Companies (Action Required for `auditor-listed`!)
- **Simca Advertis.** (`SIMCA`, cats: `IN020401`, mcap: ₹587.0 Cr)
- **Pelatro** (`PELATRO`, cats: `IN020401`, mcap: ₹355.0 Cr)
- **Value 360 Commu.** (`VALUE360`, cats: `IN020401`, mcap: ₹164.0 Cr)
- **Yaap Digital** (`YAAP`, cats: `IN020401`, mcap: ₹156.0 Cr)
- **Cash UR Drive** (`CUDML`, cats: `IN020401`, mcap: ₹150.0 Cr)
- **Pramara Promotio** (`PRAMARA`, cats: `IN020401`, mcap: ₹116.0 Cr)
- **Crayons Advertis** (`CRAYONS`, cats: `IN020401`, mcap: ₹73.0 Cr)
- **Graphisads** (`GRAPHISAD`, cats: `IN020401`, mcap: ₹44.0 Cr)
- **Radiowalla** (`RADIOWALLA`, cats: `IN020402003`, mcap: ₹14.0 Cr)
- **Veritaas Adver.** (`VERITAAS`, cats: `IN020401`, mcap: ₹8.0 Cr)

## NSE Keyword Candidates Reconciliation (90 Rows)
- Included: **29**
- Excluded: **30**
- Unaccounted: **31**

### Unaccounted NSE Keyword Candidates (Action Required for `auditor-listed`!)
- ARTNIRMAN | mainboard | Art Nirman Limited
- ARVSMART | mainboard | Arvind SmartSpaces Limited
- AVL | mainboard | Aditya Vision Limited
- CNL | mainboard | Creative Newtech Limited
- DJML | mainboard | DJ Mediaprint & Logistics Limited
- DMART | mainboard | Avenue Supermarts Limited
- EXICOM | mainboard | Exicom Tele-Systems Limited
- IMPAL | mainboard | India Motor Parts and Accessories Limited
- INFOMEDIA | mainboard | Infomedia Press Limited
- INNOVISION | mainboard | Innovision Limited
- MTNL | mainboard | Mahanagar Telephone Nigam Limited
- MUNJALSHOW | mainboard | Munjal Showa Limited
- ORIENTELEC | mainboard | Orient Electric Limited
- PATELENG | mainboard | Patel Engineering Limited
- SHYAMTEL | mainboard | Shyam Telecom Limited
- SREEL | mainboard | Sreeleathers Limited
- SURANAT&P | mainboard | Surana Telecom and Power Limited
- SUYOG | mainboard | Suyog Telematics Limited
- TECHNVISN | mainboard | TechNVision Ventures Limited
- TNTELE | mainboard | Tamilnadu Telecommunication Limited
- TTML | mainboard | Tata Teleservices (Maharashtra) Limited
- UNIINFO | mainboard | Uniinfo Telecom Services Limited
- UNIPARTS | mainboard | Uniparts India Limited
- VINDHYATEL | mainboard | Vindhya Telelinks Limited
- ACOL | emerge | Aditya Creative Ornaments Limited
- RTL | emerge | Rama Telecom Limited
- HPTL | emerge | HP Telecom India Limited
- VIESL | emerge | Vision Infra Equipment Solutions Limited
- CGRAPHICS | emerge | Creative Graphics Solutions India Limited
- KONSTELEC | emerge | Konstelec Engineers Limited
- SHUBHLAXMI | emerge | Shubhlaxmi Jewel Art Limited
