# Hand-curated public facts. Every row carries its own source URL. Fetched 2 Dec 2026 (NZDT).
AS_OF = "2026-12-02"
NZX_SRC = "https://www.nzx.com/markets/NZSX"           # market caps
NZX_CO = "https://www.nzx.com/companies/{code}"         # board & leadership
TSY = "https://www.treasury.govt.nz/information-and-services/commercial-portfolio-and-advice/commercial-portfolio/current-directors"

# direction keys
DIR = {
 'ai_tech':'AI / tech / digital','capital':'Capital and funds','energy_infra':'Energy and infrastructure',
 'primary':'Primary industries and food','government':'Government and policy','health':'Health and aged care',
 'property':'Property and construction','consumer':'Consumer, media, tourism','transport':'Transport and logistics',
 'industrial':'Industrial, materials, mining','network':'Business networks and industry bodies'}

NZX_DIR = dict(FPH='health',AIA='transport',MEL='energy_infra',IFT='energy_infra',MCY='energy_infra',CEN='energy_infra',
 FCG='primary',MFT='transport',POT='transport',ATM='primary',VNT='energy_infra',EBO='health',VCT='energy_infra',SPK='ai_tech',
 FBU='property',CNU='ai_tech',GNE='energy_infra',GNZ='property',FRW='transport',PCT='property',RYM='health',SKL='industrial',
 KPG='property',SUM='health',VHP='property',CHI='energy_infra',AIR='transport',HGH='capital',PFI='property',VSL='industrial',
 SCL='primary',BGP='consumer',ARG='property',HLG='consumer',SKC='consumer',TWR='capital',NPH='transport',TRA='consumer',
 SMI='industrial',VGL='ai_tech',SAN='primary',SPG='property',GTK='ai_tech',THL='consumer',AFT='health',NZX='capital',
 SKT='consumer',DGL='primary',LOD='energy_infra',KFL='capital',OCA='health',IPL='property',WIN='property',PEB='health',
 MCK='consumer',SML='primary',TGG='primary',GXH='health',WHS='consumer',CMO='consumer')

TSY_DIR = {
 'Guardians of New Zealand Superannuation':'capital','Accident Compensation Corporation':'capital',
 'Government Superannuation Fund Authority':'capital','National Provident Fund':'capital','Kiwi Group Capital Limited':'capital',
 'Public Trust':'capital','New Zealand Green Investment Finance Limited':'capital','Reserve Bank of New Zealand':'government',
 'Natural Hazards Commission Toka Tū Ake':'government','Transpower New Zealand Limited':'energy_infra',
 'Crown Infrastructure Delivery Limited':'energy_infra','National Infrastructure Funding and Financing Limited':'energy_infra',
 'New Zealand Infrastructure Commission/Te Waihanga':'energy_infra','KiwiRail Holdings Limited':'transport',
 'New Zealand Railways Corporation':'transport','Ferry Holdings Limited':'transport','Airways Corporation of New Zealand Limited':'transport',
 'Christchurch International Airport Limited':'transport','Dunedin International Airport Limited':'transport',"Hawke's Bay Airport Limited":'transport',
 'Crown Irrigation Investments Limited':'primary','Electricity Corporation of New Zealand Limited':'energy_infra',
 'Kordia Group Limited':'ai_tech','The Network for Learning Limited':'ai_tech','Education Payroll Limited':'government',
 'Television New Zealand Limited':'consumer','Radio New Zealand Limited':'consumer','Landcorp Farming Limited':'primary',
 'AsureQuality Limited':'primary','Animal Control Products Limited (Orillion)':'primary','Meteorological Service of New Zealand Limited':'government',
 'Quotable Value Limited':'property','New Zealand Post Limited':'transport','Southern Response Earthquake Services Limited':'government',
 'New Zealand Lotteries Commission':'government'}
TSY_TYPE = {'Guardians of New Zealand Superannuation':'capital_pool','Accident Compensation Corporation':'capital_pool',
 'Government Superannuation Fund Authority':'capital_pool','National Provident Fund':'capital_pool',
 'Reserve Bank of New Zealand':'government_body','New Zealand Infrastructure Commission/Te Waihanga':'government_body',
 'Natural Hazards Commission Toka Tū Ake':'government_body','New Zealand Lotteries Commission':'government_body','Public Trust':'government_body'}

# Measured mass for non-NZX orgs: (value_nzd_or_native, unit, date, source, note)
MASS = {
 'Guardians of New Zealand Superannuation':(94.35e9,'NZD AUM (NZ Super Fund)','2026-06-30','https://nzsuperfund.nz/assets/Publications/Annual-Reports/2026-Annual-Report/NZ-Super-Fund-Annual-Report-2026_web.pdf',''),
 'Accident Compensation Corporation':(53.5e9,'NZD funds under management','2026-06-30','https://www.acc.co.nz/assets/corporate-documents/ACC8911-acc-annual-report-2026.pdf',''),
 'NZ Growth Capital Partners (Elevate)':(421e6,'NZD Elevate fund size','2025-06-30','https://www.nzgcp.co.nz/assets/Media/NZGCP-SOI-2026-2030-FINAL.pdf',''),
 'Icehouse Ventures':(454e6,'NZD funds under management','2025-01-30','https://www.rnz.co.nz/news/business/540363/icehouse-ventures-closes-largest-ever-growth-fund-with-122-million-to-invest','site now says over $1b invested; FUM figure is Jan 2025'),
 'Foodstuffs North Island':(9.2e9,'NZD statutory revenue FY24','2024','https://www.interest.co.nz/business/128685/food-inflation-helps-foodstuffs-north-island-hit-record-revenue-92-billion-annual','FY24 is the latest figure fetched'),
 'Zespri':(6.1e9,'NZD global operating revenue 2025/26','2026-03-31','https://www.zespri.com/content/dam/zespri/nz/publications/annual-reports/Zespri-Annual-Report-2025-26.pdf',''),
 'Quayside Holdings':(2.7e9,'NZD investment fund value','UNDATED','https://www.boprc.govt.nz/your-council/council-and-region/council-controlled-organisations/quayside-holdings-limited/','page undated'),
 'Infratil':(None,'','','',''),
 'Auckland Future Fund':(1.31e9,'NZD minimum proceeds of AIA share sale invested','2024-12-04','https://ourauckland.aucklandcouncil.govt.nz/media-centre/2024/december/aff-confirms-the-sale-of-airport-shares/','initial capitalisation only'),
}

# Extra (non-NZX, non-Treasury) organisations: name -> (type, direction, source)
EXTRA_ORGS = {
 'NZ Crown (shareholding Ministers)':('government_body','government','https://www.treasury.govt.nz/information-and-services/company-and-entity-performance-advice/portfolio-companies-and-entities/types-companies-and-entities'),
 'NZ Growth Capital Partners (Elevate)':('capital_pool','capital','https://www.nzgcp.co.nz/about-us/our-people'),
 'New Zealand Trade and Enterprise':('government_body','government','https://www.nzte.govt.nz/page/our-leadership-team'),
 'Icehouse Ventures':('capital_pool','capital','https://icehouse.ventures/about'),
 'Blackbird Ventures (Aotearoa)':('capital_pool','capital','https://www.blackbird.vc/team'),
 'Punakaiki Fund / 2040 Ventures':('capital_pool','capital','https://www.punakaikifund.co.nz/about'),
 'Angel Association New Zealand':('network','network','https://www.angelassociation.co.nz/executive-committee/'),
 'BusinessNZ':('network','network','https://businessnz.org.nz/about-us/businessnz-board'),
 'EMA (Employers and Manufacturers Association)':('network','network','https://ema.co.nz/board/'),
 'Business Central':('network','network','https://businessnz.org.nz/about-us/businessnz-board'),
 'Business South':('network','network','https://businessnz.org.nz/about-us/businessnz-board'),
 'AI Forum New Zealand':('network','ai_tech','https://aiforum.org.nz/about/our-people/'),
 'Tech New Zealand':('network','ai_tech','https://technewzealand.org.nz/who-we-are/our-people/'),
 'Institute of Directors':('network','network','https://www.iod.org.nz/about-us/our-board'),
 'Xero':('company','ai_tech','https://brandfolder.xero.com/NE531UQB/as/8kk9qxj59r3sw8sgwtjpgsg/Xero_FY26_Corporate_Governance_Statement'),
 'Foodstuffs North Island':('company','primary','https://www.foodstuffs.co.nz/who-we-are/our-leaders'),
 'Zespri':('company','primary','https://www.zespri.com/content/dam/zespri/nz/publications/annual-reports/Zespri-Annual-Report-2025-26.pdf'),
 'Entrust':('holding_structure','energy_infra','https://vector.co.nz/about-us/ownership'),
 'Quayside Holdings':('holding_structure','capital','https://www.boprc.govt.nz/your-council/council-and-region/council-controlled-organisations/quayside-holdings-limited/'),
 'Bay of Plenty Regional Council':('government_body','government','https://www.boprc.govt.nz/your-council/council-and-region/council-controlled-organisations/quayside-holdings-limited/'),
 'Auckland Council':('government_body','government','https://ourauckland.aucklandcouncil.govt.nz/media-centre/2024/december/aff-confirms-the-sale-of-airport-shares/'),
 'Auckland Future Fund':('capital_pool','capital','https://ourauckland.aucklandcouncil.govt.nz/media-centre/2024/december/aff-confirms-the-sale-of-airport-shares/'),
 'Christchurch City Holdings':('holding_structure','government','https://www.treasury.govt.nz/sites/default/files/2017-12/bim-tsy-shareholding-oct17.pdf'),
 'Morrison & Co':('company','capital','https://www.alphainsights.com.au/equity-research/infratil-limited-ift/'),
 'One NZ':('company','ai_tech','https://infratil.com/our-investments/digital/'),
 'CDC Data Centres':('company','ai_tech','https://infratil.com/our-investments/digital/'),
 'Wellington Airport':('company','transport','https://www.interest.co.nz/business/141133/infratil-sharpens-focus-data-centres-and-renewable-energy-following-jump-half-year'),
 'RHCNZ Medical Imaging':('company','health','https://www.interest.co.nz/business/141133/infratil-sharpens-focus-data-centres-and-renewable-energy-following-jump-half-year'),
 'Longroad Energy':('company','energy_infra','https://infratil.com/our-investments/digital/'),
 'K1W1':('capital_pool','capital','https://icehouse.ventures/about'),
 'Jarden':('company','capital','https://icehouse.ventures/about'),
 'PIE Funds':('capital_pool','capital','https://www.rnz.co.nz/news/business/540363/icehouse-ventures-closes-largest-ever-growth-fund-with-122-million-to-invest'),
 'Spark New Zealand Limited':None, # already NZX (SPK)
 'Kinetics Group':('company','ai_tech','https://ema.co.nz/board/'),
 'BDO Auckland':('company','capital','https://ema.co.nz/board/'),
 'Craigs Investment Partners':('company','capital','https://ema.co.nz/board/'),
 'Google New Zealand':('company','ai_tech','https://technewzealand.org.nz/who-we-are/our-people/'),
 'Microsoft New Zealand':('company','ai_tech','https://aiforum.org.nz/about/our-people/'),
 'AWS New Zealand':('company','ai_tech','https://aiforum.org.nz/about/our-people/'),
 'Junction Central Limited (Junction AI)':('company','ai_tech','https://getjunction.ai/about'),
 'ANZ KiwiSaver':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
 'ASB KiwiSaver':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
 'Fisher Funds':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
 'Milford Asset Management':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
 'Westpac (BT) KiwiSaver':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
 'Generate KiwiSaver':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
 'AMP KiwiSaver':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
 'Simplicity':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
 'BNZ KiwiSaver':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
 'Booster':('capital_pool','capital','https://www.moneyhub.co.nz/best-performing-kiwisaver-funds.html'),
}

# People roles from non-NZX, non-Treasury sources: (person, org, role, source, confidence)
S_NZGCP='https://www.nzgcp.co.nz/about-us/our-people'
S_NZTE='https://www.nzte.govt.nz/page/our-leadership-team'
S_ICE='https://icehouse.ventures/about'
S_BB='https://www.blackbird.vc/team'
S_PK='https://www.punakaikifund.co.nz/about'
S_AANZ='https://www.angelassociation.co.nz/executive-committee/'
S_BNZ='https://businessnz.org.nz/about-us/businessnz-board'
S_EMA='https://ema.co.nz/board/'
S_EMA2='https://offers.ema.co.nz/board/'
S_AIF='https://aiforum.org.nz/about/our-people/'
S_TNZ='https://technewzealand.org.nz/who-we-are/our-people/'
S_IOD='https://www.iod.org.nz/about-us/our-board'
S_IODC='https://www.iod.org.nz/about-us/our-council'
S_XERO='https://brandfolder.xero.com/NE531UQB/as/8kk9qxj59r3sw8sgwtjpgsg/Xero_FY26_Corporate_Governance_Statement'
S_XERO2='https://announcements.asx.com.au/asxpdf/20261012/pdf/07564hfntx9g2k.pdf'
S_FS='https://www.foodstuffs.co.nz/who-we-are/our-leaders'
S_ZES='https://www.zespri.com/content/dam/zespri/nz/publications/annual-reports/Zespri-Annual-Report-2025-26.pdf'
S_ZES2='https://www.zespri.com/content/dam/zespri/nz/publications/Kiwiflier/kiwiflier-2026/KF-486.pdf'
S_AFF='https://ourauckland.aucklandcouncil.govt.nz/media-centre/2024/december/aff-confirms-the-sale-of-airport-shares/'
S_POTAR='https://www.port-tauranga.co.nz/wp-content/uploads/POT-2026-Integrated-Annual-Report-ID-15046.pdf'
S_JUNC='https://getjunction.ai/about'
ROLES = [
 ('Debra Hall','NZ Growth Capital Partners (Elevate)','Chair',S_NZGCP,'high'),
 ("Steve O'Connor",'NZ Growth Capital Partners (Elevate)','Deputy Chair',S_NZGCP,'high'),
 ('Marcel van den Assum','NZ Growth Capital Partners (Elevate)','Director',S_NZGCP,'high'),
 ('Paul Hocking','NZ Growth Capital Partners (Elevate)','Director',S_NZGCP,'high'),
 ('Paul Reid','NZ Growth Capital Partners (Elevate)','Director',S_NZGCP,'high'),
 ('James Pinner','NZ Growth Capital Partners (Elevate)','Chief Executive Officer',S_NZGCP,'high'),
 ('Charles Finny','New Zealand Trade and Enterprise','Chair',S_NZTE,'high'),
 ('Sarah Paterson','New Zealand Trade and Enterprise','Deputy Chair',S_NZTE,'high'),
 ('Deb Shepherd','New Zealand Trade and Enterprise','Director',S_NZTE,'high'),
 ('Victoria Spackman','New Zealand Trade and Enterprise','Director',S_NZTE,'high'),
 ('Matanuku Mahuika','New Zealand Trade and Enterprise','Director',S_NZTE,'high'),
 ('Errol Clark','New Zealand Trade and Enterprise','Director',S_NZTE,'high'),
 ('Simon Limmer','New Zealand Trade and Enterprise','Director',S_NZTE,'high'),
 ('Peter Chrisp','New Zealand Trade and Enterprise','Chief Executive','https://assets.ctfassets.net/on0b3359khf9/5wrawHg2v4pNMvv2UYZsgN/46e2ff65935028ca25bdd7ab219d9bca/Statement_of_Performance_Expectations_2026-2027.pdf','high'),
 ('Robbie Paul','Icehouse Ventures','Chief Executive Officer',S_ICE,'high'),
 ('Jack McQuire','Icehouse Ventures','Partner',S_ICE,'high'),
 ('Barnaby Marshall','Icehouse Ventures','Partner',S_ICE,'high'),
 ('Jo Wickham','Icehouse Ventures','Partner','https://icehouse.ventures/growth-fund-3','high'),
 ('Jason Wang','Icehouse Ventures','Partner','https://icehouse.ventures/growth-fund-3','high'),
 ('Tim Brown (Icehouse Ventures)','Icehouse Ventures','Venture Partner (Allbirds co-founder; kept separate from the Crown-board Tim Brown, identity not verified)',S_ICE,'high'),
 ('Phoebe Harrop','Blackbird Ventures (Aotearoa)','Partner (Auckland)','https://www.blackbird.vc/team/phoebe-harrop','high'),
 ('Samantha Wong','Blackbird Ventures (Aotearoa)','Partner (Auckland)','https://www.blackbird.vc/team/samantha-wong','high'),
 ('Lance Wiggs','Punakaiki Fund / 2040 Ventures','Co-Founder',S_PK,'high'),
 ('Nadine Hill','Punakaiki Fund / 2040 Ventures','Partner, Investment Lead',S_PK,'high'),
 ('David Flacks','Angel Association New Zealand','Non-Executive Chair',S_AANZ,'high'),
 ('Bridget Unsworth','Angel Association New Zealand','Chief Executive',S_AANZ,'high'),
 ('Trevor Dickinson','Angel Association New Zealand','Committee member',S_AANZ,'high'),
 ('Prue Halstead','Angel Association New Zealand','Committee member',S_AANZ,'high'),
 ('Warren McNabb','Angel Association New Zealand','Committee member',S_AANZ,'high'),
 ('Jack McQuire','Angel Association New Zealand','Committee member',S_AANZ,'high'),
 ('Mitali Purohit','Angel Association New Zealand','Committee member',S_AANZ,'high'),
 ('Greg Sitters','Angel Association New Zealand','Committee member',S_AANZ,'high'),
 ('Andrew Hunt','BusinessNZ','President (Board Chair)',S_BNZ,'high'),
 ('Katherine Rich','BusinessNZ','Chief Executive',S_BNZ,'high'),
 ('Greg Pollock','BusinessNZ','Board member (Chair, Business Central)',S_BNZ,'high'),
 ('John Fraser-Mackenzie','BusinessNZ','Board member (CEO, EMA)',S_BNZ,'high'),
 ('Adele Rose','BusinessNZ','Board member (Business Central)',S_BNZ,'high'),
 ('Dominique Dowding','BusinessNZ','Board member (Chair, Business South)',S_BNZ,'high'),
 ('Mike Collins','BusinessNZ','Board member (CEO, Business South)',S_BNZ,'high'),
 ('Greg Pollock','Business Central','Chair',S_BNZ,'high'),
 ('Adele Rose','Business Central','Board member',S_BNZ,'high'),
 ('Dominique Dowding','Business South','Chair',S_BNZ,'high'),
 ('Mike Collins','Business South','Chief Executive',S_BNZ,'high'),
 ('John Fraser-Mackenzie','EMA (Employers and Manufacturers Association)','Chief Executive','https://ema.co.nz/about/','high'),
 ('Melanie Dyer','EMA (Employers and Manufacturers Association)','President',S_EMA2,'medium'),
 ('Melanie Dyer','Craigs Investment Partners','Chief People Officer',S_EMA,'medium'),
 ('Andrew Hunt','EMA (Employers and Manufacturers Association)','Director',S_EMA,'high'),
 ('Andrew Hunt','Kinetics Group','Owner and Managing Director',S_EMA,'high'),
 ('Sarah Caunter','EMA (Employers and Manufacturers Association)','Director',S_EMA,'high'),
 ('Sinead Hart','EMA (Employers and Manufacturers Association)','Director',S_EMA,'high'),
 ('Michael Butler','EMA (Employers and Manufacturers Association)','Director',S_EMA,'high'),
 ('Michael Butler','Fletcher Building Limited','Chief Information Officer (executive)',S_EMA,'high'),
 ('Sarah Duffin','EMA (Employers and Manufacturers Association)','Director',S_EMA,'high'),
 ('Jugdis Parbhu','EMA (Employers and Manufacturers Association)','Director',S_EMA,'high'),
 ('Jugdis Parbhu','BDO Auckland','Managing Partner',S_EMA,'high'),
 ('Maria Mingallon','AI Forum New Zealand','Chair',S_AIF,'high'),
 ('Riki Hollings','AI Forum New Zealand','Deputy Chair',S_AIF,'high'),
 ('Riki Hollings','Spark New Zealand Limited','Employee (as listed by AI Forum)',S_AIF,'medium'),
 ('Madeline Newman','AI Forum New Zealand','Executive Director',S_AIF,'high'),
 ('Nilay Rathod','AI Forum New Zealand','Executive Council',S_AIF,'high'),
 ('Nilay Rathod','Spark New Zealand Limited','Employee (as listed by AI Forum)',S_AIF,'medium'),
 ('Tom Lintern','AI Forum New Zealand','Executive Council',S_AIF,'high'),
 ('Tom Lintern','New Zealand Post Limited','Employee (as listed by AI Forum)',S_AIF,'medium'),
 ('Buzzy Busby','AI Forum New Zealand','Executive Council',S_AIF,'high'),
 ('Buzzy Busby','Google New Zealand','Employee (as listed by AI Forum)',S_AIF,'medium'),
 ('Colby Raley','AI Forum New Zealand','Executive Council',S_AIF,'high'),
 ('Colby Raley','Microsoft New Zealand','Employee (as listed by AI Forum)',S_AIF,'medium'),
 ('Cameron Tod','AI Forum New Zealand','Executive Council',S_AIF,'high'),
 ('Cameron Tod','AWS New Zealand','Employee (as listed by AI Forum)',S_AIF,'medium'),
 ('Emma MacDonald','AI Forum New Zealand','Executive Council (Stats NZ)',S_AIF,'high'),
 ('Graeme Muller','AI Forum New Zealand','Executive Council',S_AIF,'high'),
 ('Graeme Muller','Tech New Zealand','Chief Executive Officer',S_TNZ,'high'),
 ('Delphine Ducaruge','Tech New Zealand','Chair',S_TNZ,'high'),
 ('Carol Brown','Tech New Zealand','Deputy Chair (Databricks)',S_TNZ,'high'),
 ('Bridget Snelling','Tech New Zealand','Board member (Xero)',S_TNZ,'high'),
 ('Bridget Snelling','Xero','Employee (as listed by Tech NZ)',S_TNZ,'medium'),
 ('Caroline Rainsford','Tech New Zealand','Board member (Google)',S_TNZ,'high'),
 ('Caroline Rainsford','Google New Zealand','Employee (as listed by Tech NZ)',S_TNZ,'medium'),
 ('Megan Tapsell','Tech New Zealand','Board member (ANZ)',S_TNZ,'high'),
 ('Andy Prow','Tech New Zealand','Board member',S_TNZ,'high'),
 ('Ross Buckley','Institute of Directors','Chair',S_IOD,'high'),
 ('Karen Price','Institute of Directors','Deputy Chair',S_IOD,'high'),
 ('David Glover','Institute of Directors','Director',S_IOD,'high'),
 ('Scott Mason','Institute of Directors','Director',S_IOD,'high'),
 ('Trish Oakley','Institute of Directors','President (Council)',S_IODC,'high'),
 ('Anne Urlwin','Institute of Directors','Councillor (Wellington)',S_IODC,'high'),
 ('Suse Reynolds','Institute of Directors','Councillor (Wellington)',S_IODC,'high'),
 ('David Thodey','Xero','Chair',S_XERO,'high'),
 ('Steven Aldrich','Xero','Director',S_XERO,'high'),
 ('Mark Cross','Xero','Director',S_XERO,'high'),
 ('Brian McAndrews','Xero','Director',S_XERO,'high'),
 ('Dale Murray','Xero','Director',S_XERO,'high'),
 ('Susan Peterson','Xero','Director',S_XERO,'high'),
 ('Mark Durcan','Xero','Director (appointed 12 Oct 2026)',S_XERO2,'high'),
 ('Dean Waddell','Foodstuffs North Island','Chair',S_FS,'high'),
 ('Steven Joyce','Foodstuffs North Island','Director (listed on board page)',S_FS,'medium'),
 ('Nathan Flowerday','Zespri','Chair and Grower Director',S_ZES,'high'),
 ('Lain Jager','Zespri','Grower Director',S_ZES,'high'),
 ('Michael Ahie','Zespri','Independent Director',S_ZES2,'high'),
 ('Chris Swasbrook','Auckland Future Fund','Chair',S_AFF,'high'),
 ('Fraser Whineray','Quayside Holdings','Quayside appointee to POT board (independent Quayside director; service concluding 30 Sep 2026)',S_POTAR,'medium'),
 ('Ken Shirley','Quayside Holdings','Quayside appointee to POT board (councillor)',S_POTAR,'high'),
 ('Tom Hall-Taylor','Junction Central Limited (Junction AI)','Founder and Director',S_JUNC,'high'),
]

# Org -> org edges: (src, dst, type, value, unit, date, source, confidence)
S_TSYTYPES='https://www.treasury.govt.nz/information-and-services/company-and-entity-performance-advice/portfolio-companies-and-entities/types-companies-and-entities'
S_BIM='https://www.treasury.govt.nz/sites/default/files/2025-03/bim-state-owned-enterprises-jan-2025.pdf'
S_IFT='https://infratil.com/our-investments/digital/'
S_IFT2='https://www.interest.co.nz/business/141133/infratil-sharpens-focus-data-centres-and-renewable-energy-following-jump-half-year'
S_RNZ='https://www.rnz.co.nz/news/business/540363/icehouse-ventures-closes-largest-ever-growth-fund-with-122-million-to-invest'
ORG_EDGES = [
 ('NZ Crown (shareholding Ministers)','MEL','owns_pct',51.1,'%','2025-03',S_BIM,'high'),
 ('NZ Crown (shareholding Ministers)','MCY','owns_pct',51.4,'%','2025-03',S_BIM,'high'),
 ('NZ Crown (shareholding Ministers)','GNE','owns_pct',51.2,'%','2025-03',S_BIM,'high'),
 ('NZ Crown (shareholding Ministers)','AIR','owns_pct',51.0,'%','2025-03',S_BIM,'high'),
 ('NZ Crown (shareholding Ministers)','Christchurch International Airport Limited','owns_pct',25,'%','2025-03',S_BIM,'high'),
 ('NZ Crown (shareholding Ministers)','Dunedin International Airport Limited','owns_pct',50,'%','2025-03',S_BIM,'high'),
 ('NZ Crown (shareholding Ministers)',"Hawke's Bay Airport Limited",'owns_pct',50,'%','2025-03',S_BIM,'high'),
 ('Christchurch City Holdings','Christchurch International Airport Limited','owns_pct',75,'%','2017-10','https://www.treasury.govt.nz/sites/default/files/2017-12/bim-tsy-shareholding-oct17.pdf','medium'),
 ('Entrust','VCT','owns_pct',75.1,'%',AS_OF,'https://vector.co.nz/about-us/ownership','high'),
 ('Quayside Holdings','POT','owns_pct',54.14,'%','2026',S_POTAR,'high'),
 ('Bay of Plenty Regional Council','Quayside Holdings','owns_pct',100,'%','2024','https://quaysideholdings.co.nz/wp-content/uploads/Quayside-Annual-Report-2024_Web2_Final.pdf','high'),
 ('Auckland Council','Auckland Future Fund','capital_flow',1.31e9,'NZD','2024-12-04',S_AFF,'high'),
 ('Morrison & Co','IFT','partners_with',None,'external manager','2026-05-28','https://www.alphainsights.com.au/equity-research/infratil-limited-ift/','medium'),
 ('IFT','One NZ','owns_pct',99.8,'%',AS_OF,S_IFT,'high'),
 ('IFT','CDC Data Centres','owns_pct',49.7,'%',AS_OF,S_IFT,'high'),
 ('IFT','Wellington Airport','owns_pct',66,'%','2026-11-18',S_IFT2,'high'),
 ('IFT','RHCNZ Medical Imaging','owns_pct',57,'%','2026-11-18',S_IFT2,'high'),
 ('IFT','Longroad Energy','owns_pct',42,'%','2026-11-18',S_IFT2,'high'),
 ('IFT','CEN','owns_pct',5.4,'%','2026-05-28','https://www.alphainsights.com.au/equity-research/infratil-limited-ift/','low'),
 ('Simplicity','Icehouse Ventures','owns_pct',None,'shareholder (2019)','2019',S_ICE,'high'),
 ('Jarden','Icehouse Ventures','owns_pct',None,'shareholder (2019)','2019',S_ICE,'high'),
 ('K1W1','Icehouse Ventures','owns_pct',None,'shareholder (2019)','2019',S_ICE,'high'),
 ('Simplicity','Icehouse Ventures','invests_in',None,'LP in Growth Fund II (3 KiwiSaver managers ~$40m combined)','2025-01-30',S_RNZ,'high'),
 ('Generate KiwiSaver','Icehouse Ventures','invests_in',None,'LP in Growth Fund II (3 KiwiSaver managers ~$40m combined)','2025-01-30',S_RNZ,'high'),
 ('PIE Funds','Icehouse Ventures','invests_in',None,'LP in Growth Fund II (3 KiwiSaver managers ~$40m combined)','2025-01-30',S_RNZ,'high'),
 ('Guardians of New Zealand Superannuation','NZ Growth Capital Partners (Elevate)','partners_with',None,'Guardians oversee Elevate as limited partner','2026-06-28','https://www.nzgcp.co.nz/assets/Media/NZGCP-SOI-2026-2030-FINAL.pdf','high'),
 ('Business Central','BusinessNZ','member_of',None,'regional association','',S_BNZ,'high'),
 ('Business South','BusinessNZ','member_of',None,'regional association','',S_BNZ,'high'),
 ('EMA (Employers and Manufacturers Association)','BusinessNZ','member_of',None,'regional association','',S_BNZ,'high'),
]
# Crown 100%-owned SOEs from the Treasury BIM (Table 1)
SOE_100 = ['Airways Corporation of New Zealand Limited','Animal Control Products Limited (Orillion)','AsureQuality Limited',
 'Electricity Corporation of New Zealand Limited','KiwiRail Holdings Limited','Kordia Group Limited','Landcorp Farming Limited',
 'Meteorological Service of New Zealand Limited','New Zealand Post Limited','New Zealand Railways Corporation','Quotable Value Limited',
 'Transpower New Zealand Limited','Kiwi Group Capital Limited','Southern Response Earthquake Services Limited']

SME = dict(firms=546732, share='97% of firms have fewer than 20 employees', gdp='26% to over a quarter of GDP', emp='28% of employees (about 650,000 people)',
 src='https://www.beehive.govt.nz/sites/default/files/2020-12/Small%20Business.pdf', src2='https://www.businessmigrationnz.co.nz/images/ebook/small-business-factsheet-2020.pdf', date='Feb 2019 business demography (MBIE, published 2020)')
