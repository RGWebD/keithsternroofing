# -*- coding: utf-8 -*-
"""All facts for the Keith Stern Roofing preview. Every line is sourced in notes.md."""
NAME='Keith Stern Roofing'
LEGAL='Stern Contracting Inc.'
PHONE='(904) 272-0244'; TEL='+19042720244'
FAX='(904) 272-4093'
EMAIL='keithsternroofing@yahoo.com'
STREET='656 Blanding Blvd'; CITY='Orange Park'; REGION='FL'; ZIP='32073'
ADDR=f'{STREET}, {CITY}, {REGION} {ZIP}'
LAT=30.1502394; LNG=-81.7550836
GMAPS='https://www.google.com/maps/place/Keith+Stern+Roofing/@30.1502394,-81.7550836,17z/data=!4m6!3m5!1s0x88e5c42f0762d54f:0xe39a59cf83cebdc8!8m2!3d30.1502394!4d-81.7550836!16s%2Fg%2F1tdvk_fs'
DIRS='https://www.google.com/maps/dir/?api=1&destination=Keith+Stern+Roofing,+656+Blanding+Blvd,+Orange+Park,+FL+32073'
OLDSITE='https://www.keithsternroofing.com/'
RATING=4.7; REVIEWS=44
LIC='CCC1325623'
DBPR_URL='https://www.myfloridalicense.com/portalsearches/VerifyLicensee/Results?LicNbr=CCC1325623&SearchType=SearchByLicenseNumber'
SUNBIZ_URL='https://search.sunbiz.org/Inquiry/CorporationSearch/SearchResults/EntityName/STERN%20CONTRACTING%20INC./Page1'
HOURS=[('Monday','08:00','17:00'),('Tuesday','08:00','17:00'),('Wednesday','08:00','17:00'),('Thursday','08:00','17:00'),('Friday','08:00','17:00'),('Saturday',None,None),('Sunday',None,None)]
HOURS_TXT='Mon–Fri 8 AM–5 PM · Sat & Sun closed'
AREAS=['Orange Park','Fleming Island','Green Cove Springs','Middleburg','Lake Asbury','Argyle (Jacksonville)']
BRANDS=['Owens Corning','Atlas','CertainTeed','GAF','IKO']

# photos: key -> (file, alt)
PH={
 'roofer':('roofer-laying-shingles','A Keith Stern Roofing crew member laying dimensional shingles along a roof edge'),
 'gable':('finished-roof-gable-home','A finished dark shingle roof on a gabled Clay County home with holiday wreaths'),
 'chimney':('new-roof-chimney-backyard','A new shingle roof and chimney seen from the back yard'),
 'tearoff':('tear-off-underlayment-drip-edge','Old shingles coming off, with new drip edge and underlayment going on'),
 'reframe':('porch-roof-reframing','Porch roof being reframed and re-decked behind a wooden deck'),
 'underlay':('underlayment-shingle-bundles','New underlayment rolled out with shingle bundles staged on the roof'),
 'porch':('porch-framing-supports','Temporary supports under a porch roof during the job'),
 'gutters':('old-gutters-fascia-removed','Old gutters and fascia pulled off and laid on the lawn'),
 'drivetruck':('dump-truck-on-driveway','The Stern Roofing dump truck parked on a customer driveway, no dumpster'),
 'dumptruck':('stern-roofing-dump-truck','The black-and-orange Stern Roofing dump truck'),
 'limb':('tree-limb-on-roof','A fallen tree limb lying across a shingle roof'),
 'office':('office-warehouse-656-blanding','The blue metal office and warehouse at 656 Blanding Blvd with a lettered company pickup'),
 'yard':('warehouse-yard-pickup','The fenced yard behind the warehouse with the company pickup'),
 'sign':('blue-white-sign-656-blanding','The blue-and-white Keith Stern Roofing sign at 656 Blanding Blvd'),
 'keith':('keith-stern-portrait','Keith Stern in a Stern Roofing shirt at his office desk'),
}

SERVICES=[
 # id, name, short, body, photo, sources
 ('reroof','Re-roofs & full replacements','Tear-off to final inspection, usually wrapped up in a day or two.',
  'Most residential roofs here last about 20 years, their site says, and many have rotten underlayment or wood rot around the edges by then. Once the old shingles are off, every roof gets inspected and rotten wood is always replaced. Keith walks each roof and points out problem areas so it goes on right the first time.',
  'gable',['Their website','Customer reviews']),
 ('repairs','Repairs & leak hunting','Missing shingles, rotten wood, and the leak nobody else could find.',
  'From replacing missing shingles or rotten wood to locating and properly eliminating leaks, no job is too big or too small. One reviewer had three other companies out for a leak; Keith walked to the end of the driveway, looked up and pointed to the fix.',
  'porch',['Their website','Google review']),
 ('storm','Storm & emergency calls','Tree limb through the roof and rain on the way? Call the office.',
  'Customers describe Keith and crew arriving within two hours, cutting up a limb, hauling it to the curb and putting on a water-tight temporary patch before the rain. Another had a leak during a severe storm fixed almost immediately.',
  'limb',['Google reviews','Their website']),
 ('chimney','Chimneys & crickets','Chimney rebuilds, caps and the cricket behind them.',
  'Reviewers mention chimneys rebuilt with the roof, a 45-year-old chimney cap repaired, and a chimney and cricket redesigned and rebuilt during a full replacement.',
  'chimney',['Google reviews']),
 ('gutters','Gutters, downspouts & fascia','Channel the water away and stop wood rot before it starts.',
  'Gutters and downspouts carry debris and water away from the house and help prevent wood rot. They can help you decide where you need them and make them part of the roof project. Customers mention fascia replaced and new gutters along with their roofs.',
  'gutters',['Their website','Google reviews']),
 ('flashing','Flashing & waterproofing','Metal where roof areas meet, diverters over doors and A/C units.',
  'Flashing, applied correctly, prevents leaks where roof areas converge and channels water away from spots that might pond. Metal diverters over doorways and around A/C units keep water from causing wood rot. Every roof is inspected for recommended flashing.',
  'tearoff',['Their website']),
 ('vent','Attic ventilation','Off-ridge vents, shingle-over ridge vents, power fans (electric and solar).',
  'Proper ventilation pulls hot air out of the attic and extends the life of the shingles. Keith goes over the existing venting and recommends anything extra to keep the roof cooler in the Florida sun.',
  None,['Their website']),
 ('skylights','Skylights','Polycarbonate domes, metal-curb units with Low-E glass, or tubular models.',
  'Skylights add natural light to dark rooms and small spaces, in many styles and sizes. One reviewer had two skylights included in a total roof replacement.',
  None,['Their website','Google review']),
 ('flat','Flat & low-slope roofs','Modified bitumen: heat-welded, glue-down or self-adhered.',
  'Flat roofs need special materials. Their site explains that heat-welded systems are for completely flat roofs, while glue-down and self-adhered systems need a slight pitch. They have applied modified bitumen for decades and pick the right system for the roof.',
  None,['Their website']),
 ('solar','Roofs with solar panels','Working alongside your solar installer.',
  'A customer with 12 solar panels says Keith worked closely with the solar installer and did extra work to help ensure a tight contact.',
  None,['Google review']),
]

# process (their own "What to expect" lists, About page) -> roof builder layers
STEPS=[
 ('Estimate','Keith walks the roof','Thorough inspection of the existing roof and its condition, evaluation of any repairs or enhancements, a measured drawing noting problem areas, and digital photos as needed.',None,0),
 ('Proposal','Sit down with you','A written and oral presentation of findings and proposed solutions, a detailed explanation of the installation, pricing discussed, and you make the decision.',None,0),
 ('Permit & protect','Permit, notice, full tarps','Before installation they obtain the building permit and notice of commencement, then protect the grounds and home with full tarps. A full-size dump truck stays on site: no container.','drivetruck',1),
 ('Tear-off','Down to the deck','The old shingles come off and every roof is inspected once they do. Rotten wood is always replaced.','tearoff',2),
 ('Deck & framing','Solid wood underneath','Rotten decking and framing get replaced so the new roof has something sound to nail into.','reframe',3),
 ('Underlayment','Dry-in','Underlayment rolls out and drip edge and flashing go on where roof areas meet, so water is channeled away.','underlay',4),
 ('Shingles','Course by course','Shingles go on with ring-shank nails, following Florida Building Code, from the eave up to the ridge.','roofer',5),
 ('Ridge & vents','Cap it off','Ridge cap and any recommended ventilation finish the roof line.','chimney',6),
 ('Clean-up & final','Swept, inspected, papered','The work area is maintained and cleaned, the yard is swept for nails, the final inspection is ordered and the warranty paperwork is done.','gable',7),
]

REVIEWS_G=[
 ('Philip M.','a month ago','This is the 2nd time Keith Sterns has replaced my roof. His crew gets the job completely done in two days. Everything next to the house is tarped. The workmanship is the best. When the roof is finished, the crew cleans everything up and the entire yard is swept for nails. Great job!'),
 ('Mona B.','3 years ago','Needed emergency repair due to tree limb through roof and heavy rain expected that afternoon. Keith and crew arrived within 2 hours. They removed limb, cut it up, and hauled it to curb. Then they put a water tight temporary patch on hole. They saved me $$$$hundreds in water damage. I highly recommend.'),
 ('Kenny G.','2 months ago','Keith came out and gave me a very detail estimate of what needed to be done, the price was great, I am very happy with the work performed, I would highly recommend if you want Honesty and the work performed right'),
 ('Virginia F.','2 months ago',"I couldn't be happier with my experience with Keith Stern Roofing. From beginning to end, they were professional and easy to work with. The crew paid attention to every detail and left my property spotless. The quality of the roof is outstanding! I highly recommend Keith Stern Roofing to anyone needing roof work. Five stars all the way!"),
 ('Chris Franzoni','3 weeks ago','I have used Keith three times now. A bunch of years back, I had leak that nobody could seem to find, had at least three other roofing companies come out. Keith came in, I showed him where the water was ending up.. he walked to the end of the driveway looked up, pointed to what needed to be fixed. Leak was gone for good. A years later, when Homeowners Insurance said they would drop me unless I replaced the roof, Keith got the business. His team did great work. Recently, during a shower remodel, a leak was discovered. The builder wanted to get the wall closed up to be able to stay on schedule, and I managed to get Keith out to the house on very short notice. His man made the repairs and my remodel continued on schedule. I highly recommend Keith and his team, they are all top notch.'),
 ('J D.','7 months ago',"I've used Keith Stern for new roofs twice now in the last two years. Their quality and work ethic is excellent. The pricing is very reasonable. This is a company that I've recommended over and over to others because I know how good they are. No surprises. Honest. Trustworthy. Quality."),
 ('Christina C.','3 years ago','We just got our new roof installed last week. Kieth was extremely professional, reasonably priced and highly recommended throughout my town. He has been in the roofing business for a very long time and knows what he is doing and it shows! Our roof was installed within a day. I wouldn\'t recommend anyone else!'),
 ('Lyndon H.','a week ago','A great experience from start to end. Keith and his professional team did an amazing job. I highly recommend.'),
 ('John P.','a year ago','Several months ago, during a severe storm, I developed a roof leak. … I called Stern Roofing, and Keith came out, almost immediately, assessed and fixed the problem … I got a bid from Keith and 2 others for replacement. … I choose him because of his reputation Reputation trumps cost. I had 12 solar panels on the roof, and Keith worked closely with my solar man and did extra work, not in our contract, to help insure a tight contact. … Would highly recommend'),
 ('Terry T.','6 years ago (edited)','If you want a fabulous quality roof done, then Stern Roofing is the place!!! … Keith inspects the roof himself, he doesn\'t send someone else to do the job. I had my chimney rebuilt, fascia replaced, the complete roof redone, to code. there is no dumpster left in your driveway each day … everything cleaned up daily. …'),
 ('aubri O.','2 months ago','Absolutely wonderful experience. Keith is absolutely professional, answers all of your questions, is fair in pricing and service, is old school when doing business (which I love) and provides superior products. Kathy his office manager is …'),
 ('Mariann D.','3 years ago','Very satisfied with Keith & his team even Kathy in the office! Everyone was professional friendly. The roof the paint the gutters & filters installed by Erickson all done with excellence and left my property tidy when they left. … 30 years in business says you do it right.'),
]
HOME_REVIEWS=[0,1,2,3]
REVIEWS_SITE=[
 ('J in Fleming Island, FL',"Keith, Kathy and their Team were excellent every step. The crew was excellent with their work and did a great job! I would highly recommend. A man of his word and a handshake. Extremely hard, polite workers that did an excellent job. Can't say enough good things. Once completed, two corners the crew did not like how they looked, so they got back up and re-did them to their satisfaction. Forget estimates, just call Keith Stern Roofing! Thanks Keith and Team!"),
 ('Jose in Orange Park, FL','I had my carport roof re-done, not the biggest project, then a few days later a bad storm swept trough, a branch came down and pierces the roof of the house. While I was outside looking at it, Mr. Stern drove in (he was checking on all his customers) he climbed up and patched the whole. I was impressed beyond words.'),
 ('Frederick in Fleming Island, FL',"Stern Roofing replaced our roofing 9 years ago. We were particularly interested in a roof that would not soil due to the pine trees in the area. Keith insisted his roof would not soil. Our previous roof required occasional cleaning. Thankfully, a hail storm came to our rescue and we had the opportunity to replace the roof and chose Keith after a thorough survey of available contractors. Now 9 years later, the roof looks the same as on the day after installation. Recently, we encountered a roof issue not of Stern's doing, but Keith agreed to make the repair at no cost, well after any reasonable requirement to do so. Service well after the sale! Thanks a bunch Keith!"),
 ('Jack and Gloria in Orange Park, FL','We have owned our home for nearly 40 years and replaced our roof twice, both times by Keith Stern. This company and its dedicated crews are the moat coordinated, expert, attention to detail group I have ever seen. Our finished product is an example of the finest roofing replacement I have seen. If you are looking for a roofer, let me save you a lot of time and frustration. Call Keith! The price is totally apropriate, the quality is outstanding and his crew is courteious and proud of their work. So are we.'),
 ('Donna in Orange Park, FL',"Keith, Kathy and Team, I can't thank you enough for the friendly, professional and expert care you provided installing a new roof, chimney cap and arranged for the gutter installation. The experiences was worry-free and pleasant. Thank you!"),
 ('Mac in Orange Park, FL','2007 Keith Sterns laid me a new roof. 2024 my home owners insurance dropped me. Keith came over to inspect and make a roof repair, at no cost, great customer service !'),
]

ROOFCHECK=[
 ('leak','A leak or water stain','Leak / water stain inside'),
 ('storm','Storm or tree damage','Storm or tree-limb damage'),
 ('insurance','Insurance wants a new roof','Insurance company asking for a roof replacement'),
 ('old','Roof is about 20 years old','Older roof, thinking about a re-roof'),
 ('missing','Missing or lifted shingles','Missing or lifted shingles'),
 ('chimney','Chimney or flashing','Chimney / flashing issue'),
 ('gutters','Gutters or fascia','Gutters / fascia / wood rot'),
 ('skylight','Skylight','Skylight install or leak'),
 ('flat','Flat or low-slope roof','Flat / low-slope roof'),
 ('solar','Roof with solar panels','Roof with solar panels'),
]

FAQ=[
 ('Is Keith Stern Roofing licensed in Florida?',f'Yes. The Florida Department of Business and Professional Regulation lists Keith Stern Roofing (Keith Kirk Stern) as a Certified Roofing Contractor, license {LIC}, status Current, Active, expiring 08/31/2028. The original license date is 10/23/2002. You can check it yourself on myfloridalicense.com.'),
 ('Where is the office?',f'The office and warehouse are at {ADDR}, under the blue-and-white sign. Phone {PHONE}. Hours are Monday to Friday, 8 AM to 5 PM.'),
 ('How long has the company been around?','Their website says the company was founded in 1984 and that Keith has nearly 40 years of roofing experience. State records show the Florida corporation, Stern Contracting Inc., was filed in 1992 and Keith\'s state roofing license dates to 2002.'),
 ('Which areas do they serve?','Their website lists Orange Park, Fleming Island, Green Cove Springs, Middleburg, Lake Asbury and Argyle (Jacksonville).'),
 ('Who does the work: employees or subcontractors?','Their website says the crew is made up of dedicated employees, not subcontractors, and that they use their own equipment, including work trucks and dump trucks.'),
 ('Will there be a dumpster in my driveway?','Their process calls for a full-size dump truck on the property instead of a container, and reviewers mention there is no dumpster left in the driveway and everything is cleaned up daily.'),
 ('How long does a re-roof take?','It depends on the house. Reviewers describe roofs installed within a day and crews finishing in two days.'),
 ('Who pulls the permit?','Their process says that before installation they obtain the building permit and notice of commencement, and the final inspection is ordered when the job is done.'),
 ('What shingles do they install?','Mostly asphalt fiberglass shingles: standard 3-tab and upgraded architectural (dimensional) shingles, from manufacturers including Owens Corning, Atlas, CertainTeed, GAF and IKO, plus modified bitumen for flat roofs. Ask the office about current manufacturer warranty terms.'),
 ('Are estimates free?','Their website advertises free estimates. Call the office at (904) 272-0244 to set one up.'),
 ('Does anyone speak Spanish?','Their website says they have team members who speak Spanish.'),
 ('What should I ask any roofer before I hire them?','Their own FAQ is a contractor-selection guide: check for a permanent place of business, a state license, how long they\'ve been in business, long-term references, how complaints get resolved, what the workmanship warranty really covers, and that the proposal names the exact product, color, permit, clean-up and payment terms.'),
]

# Profiles confirmed as theirs (see notes.md "Profiles")
SOCIAL=[
 ('Facebook','https://www.facebook.com/KeithSternRoofingFL/'),
 ('Instagram','https://www.instagram.com/ksroofing7/'),
 ('Yelp','https://www.yelp.com/biz/CqTbSOgt_8ZTZ8faeNU8Sw'),
 ('BBB','https://www.bbb.org/us/fl/orange-park/profile/roofing-contractors/keith-stern-roofing-0403-2696'),
]
