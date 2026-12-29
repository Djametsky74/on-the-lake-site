import html, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from site_terms import TERMS, REVIEWS, render_terms
S=os.environ.get("SITE_DIR",os.path.join(os.path.dirname(os.path.abspath(__file__)),"site"))
E=html.escape
PHONE="(936) 646-3824"; TEL="tel:+19366463824"
ADDR="15152 US Hwy 190 West, Onalaska, TX 77360"
GMAPS="https://www.google.com/maps/dir/?api=1&amp;destination=15152+US+Hwy+190+W+Onalaska+TX+77360"

NAV=[("index.html","Home",None),
 ("amenities.html","Amenities",[("restaurant.html","Pacific Yard House restaurant"),("amenities.html#propane","Propane sales and refills"),("amenities.html#marina","Marina and boat launch"),("amenities.html#pool","Lakeside pool and hot tub"),("amenities.html#beach","Beach and kayak rentals"),("amenities.html","All amenities")]),
 ("ways-to-stay.html","Ways to Stay",[("ways-to-stay.html#cabins","Cabins"),("ways-to-stay.html#rv-sites","RV sites"),("ways-to-stay.html#glamping","Glamping"),("ways-to-stay.html#tent-sites","Tent sites"),("ways-to-stay.html#long-term","Long-term stays"),("policies.html","Policies")]),
 ("gallery.html","Gallery",None),
 ("things-to-do.html","Things to Do",None),
 ("resort-map.html","Resort Map",[("resort-map.html#map","Resort map"),("resort-map.html#directions","Directions")]),
]

def header(cur):
    items=[]
    for href,label,sub in NAV:
        ac=' aria-current="page"' if href==cur or (cur=="restaurant.html" and href=="amenities.html") or (cur=="policies.html" and href=="ways-to-stay.html") else ""
        if sub:
            items.append(f'<div class="dd"><a href="{href}"{ac}>{label} <span aria-hidden="true">▾</span></a><div class="dd-menu">'+"".join(f'<a href="{h}">{l}</a>' for h,l in sub)+'</div></div>')
        else:
            items.append(f'<a href="{href}"{ac}>{label}</a>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><b>Family owned and operated</b>Welcome home to the lake. We're glad you're here.</div>
<header class="site-header"><div class="bar">
<a class="logo" href="index.html"><img src="assets/img/logo-white.png" alt="On The Lake RV Resort, home" width="207" height="110"></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">
{"".join(items)}
<a class="btn btn-gold" href="index.html#book">Stay with us</a>
</nav></div></header>'''

FOOTER=f'''<footer class="site-footer">
<div class="cols">
<div class="col brand"><img src="assets/img/logo-white.png" alt="On The Lake RV Resort" width="181" height="96" loading="lazy"><p style="margin:8px 0 0">15152 US Hwy 190 West<br>Onalaska, TX 77360</p><a class="btn btn-gold" href="index.html#book">Stay with us</a></div>
<div class="col"><strong>Contact</strong><a href="{TEL}">{PHONE}</a><a href="mailto:guestservices@onthelakervresort.com">guestservices@onthelakervresort.com</a><span>Office: 9 AM to 5 PM daily</span><a href="{GMAPS}">Get directions</a></div>
<div class="col"><strong>Explore</strong><a href="amenities.html">Amenities</a><a href="ways-to-stay.html">Ways to stay</a><a href="restaurant.html">Restaurant</a><a href="gallery.html">Gallery</a><a href="things-to-do.html">Things to do</a><a href="resort-map.html">Resort map</a></div>
<div class="col"><strong>Follow us</strong><a href="https://www.facebook.com/onthelakerv" data-social="facebook">Facebook</a><a href="https://www.instagram.com/onthelakerv/" data-social="instagram">Instagram</a><a href="#" data-social="youtube">YouTube</a><a href="https://www.tripadvisor.com/Hotel_Review-g56397-d4801692-Reviews-On_The_Lake_Rv_And_Cabin_Resort-Onalaska_Texas.html" data-social="tripadvisor">Tripadvisor</a><a href="https://www.google.com/maps/search/?api=1&amp;query=On+The+Lake+RV+Resort+Onalaska+TX">Google reviews</a></div>
</div>
<div class="legal"><span>© <span id="year">2026</span> On The Lake RV and Cabin Resort · Family owned and operated · Formerly Lake Livingston KOA</span><a href="policies.html">Policies and terms</a></div>
</footer>'''

def page(fn,title,desc,cur,body,extra_head=""):
    doc=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="assets/img/aerial.jpg">
<link rel="icon" type="image/png" href="assets/img/logo-navy.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">{extra_head}
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="js/site.js"></script>
</body>
</html>
'''
    open(os.path.join(S,fn),"w").write(doc)

def phero(img,eyebrow,h1,p):
    return f'<section class="page-hero"><img src="assets/img/{img}" alt=""><div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p>{p}</p></div></section>'

CTA=f'''<section class="cta-band"><img src="assets/img/sunset.jpg" alt="" loading="lazy"><div class="inner">
<h2>Your sunset is waiting</h2><p>Reserve online in a few minutes, or call the office, open 9 AM to 5 PM every day.</p>
<div class="btns"><a class="btn btn-gold" href="index.html#book">Stay with us</a><a class="btn btn-line-w" href="{TEL}">Call {PHONE}</a></div></div></section>'''

BOOK=f'''<section class="booking" aria-label="Check availability"><form id="book-form" novalidate>
<label>Arrival<input type="date" name="arrival" required></label>
<label>Departure<input type="date" name="departure" required></label>
<label class="sm">Adults<input type="number" name="adults" min="1" max="12" value="2" inputmode="numeric"></label>
<label class="sm">Children<input type="number" name="children" min="0" max="12" value="0" inputmode="numeric"></label>
<label>Stay type<select name="type"><option value="cabin">Cabin</option><option value="rv">RV site</option><option value="tent">Tent site</option><option value="glamping">Glamping</option></select></label>
<button type="submit" class="btn btn-gold">Stay with us</button>
<p class="msg" role="status" hidden></p>
<p class="note">Secure reservations through Campspot. Your dates and guests carry over to the booking page.</p>
</form></section>'''

NEWS='''<section class="newsletter"><form id="news-form">
<div style="flex:1 1 380px"><h2>News and offers from the lake</h2><p>A note from us now and then, with updates and special offers. No spam.</p></div>
<div class="fields"><label>Email address<input type="email" name="email" placeholder="you@example.com" required autocomplete="email"></label><button type="submit" class="btn btn-gold">Sign up</button></div>
<p class="msg" role="status" hidden></p>
</form></section>'''

STAYS=[
 ("cabins","Cabins","cabin2.jpg","Cabin 2 with its covered porch and patio table","Heat and AC, mini-fridge and microwave, with a porch for evenings outside.","From $135 / night","Nov 1 to Feb 28. From $181 Mar 1 to Oct 31.","View cabins"),
 ("rv-sites","RV Sites","beach-rvs.jpg","Motorhomes parked on lakefront RV sites above the beach","Pull-through and back-in sites with full 30/50 amp hookups.","From $56 / night","Nov 1 to Feb 28. From $60 Mar 1 to Oct 31.","View RV sites"),
 ("glamping","Glamping","glamping.jpg","Glamping safari tent with a covered wooden deck and table","Furnished glamping tents on the property, run by our partner Branch Out Glamping.","","Booked on the Branch Out Glamping website","Book glamping"),
 ("tent-sites","Tent Sites","tent.jpg","Tents and a picnic table among the pines at sunset","Pitch a tent near the water, with the beach and restrooms close by.","From $30 / night","Rates vary by season.","View tent sites"),
 ("long-term","Long-Term Stays","sunset.jpg","Sunset on the lake","Settle in for the season. Monthly rates for snowbirds, travel workers and anyone staying a while.","From $450 / month","Call the office to set it up.","See long-term stays"),
]

# ---------------- HOME ----------------
stay_cards="".join(f'''<article class="card"><img src="assets/img/{img}" alt="{E(alt)}" loading="lazy"><div class="body"><h3>{t}</h3><p>{d}</p><div style="margin-top:auto">{f'<p class="price">{pr}</p>' if pr else ''}<p class="price-note">{pn}</p></div><a class="more" href="ways-to-stay.html#{i}">{lk}</a></div></article>''' for i,t,img,alt,d,pr,pn,lk in STAYS)
home=f'''<div class="hero-video">
<video id="hero-video" src="assets/video/lake-hero.mp4" poster="assets/img/aerial.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Drone video of the resort, its beach and marina on Lake Livingston"></video>
<button class="video-toggle" type="button">Pause video</button>
</div>
<div id="book">{BOOK}</div>
<!-- SPECIAL OFFER: remove the word "hidden" below and change the text to show an offer on the home page. -->
<div class="offer" hidden><div class="wrap"><b>Special offer</b><span>Type the offer here.</span></div></div>
<section class="points" aria-label="Why stay with us"><div class="wrap">
<div><h2>Our own beach</h2><p>Spread out a towel, wade in and watch the sunset from the sand.</p></div>
<div><h2>Right on Lake Livingston</h2><p>Launch from our marina straight onto the lake. No trailering across town.</p></div>
<div><h2>Right off Hwy 190 W</h2><p>A paved, easy drive in, with no rough back roads.</p></div>
</div></section>
<section class="section"><div class="wrap split">
<div><p class="eyebrow">Onalaska, Texas · Lake Livingston</p>
<h1 style="margin-bottom:18px">A beach, a marina and Lake Livingston, right off Hwy 190</h1>
<p class="lead">On The Lake sits on a peninsula where Hwy 190 crosses Lake Livingston, with cabins, RV sites and tent sites minutes from the water. Relax on our beach, launch your boat from the marina, rent a kayak, swim in the lakeside pool, and walk over to dinner at Pacific Yard House on the water.</p>
<p class="lead">Some sites sit right on the water and others are a short walk away. Ask us when you book and we'll help you pick.</p>
<div class="btns"><a class="btn btn-navy" href="#book">Stay with us</a><a class="btn btn-line" href="resort-map.html#directions">Get directions</a></div></div>
<div class="photo-pair"><img src="assets/img/shoreline.jpg" alt="Lake Livingston shoreline with picnic tables" loading="lazy"><img src="assets/img/sunset.jpg" alt="Sunset over Lake Livingston behind a tree" loading="lazy"></div>
</div></section>
<section class="section navy" aria-label="Guest reviews"><div class="wrap"><div class="section-head"><p class="eyebrow" style="color:#BFE0F5">Guest reviews</p><h2>What our guests say</h2></div><div class="grid">'''+"".join(f'<figure class="quote"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{q}”</blockquote><figcaption>{n}</figcaption></figure>' for q,n in REVIEWS)+'''</div></div></section>
<section class="section" id="stay"><div class="wrap">
<div class="section-head"><p class="eyebrow">Ways to stay</p><h2>Pick your spot by the lake</h2>
<p class="lead">Starting rates are shown so you can compare at a glance. Off season runs Nov 1 to Feb 28 and peak season Mar 1 to Oct 31. Weekends and holidays may cost more.</p></div>
<div class="grid">{stay_cards}</div>
</div></section>
<section class="section tint"><div class="wrap">
<div class="section-head"><p class="eyebrow">Amenities</p><h2>Everything you need, right here at the lake</h2></div>
<div class="grid wide">
<article class="card dark"><img src="assets/img/restaurant.jpg" alt="Pacific Yard House on the Lake, seen from the water beside the marina" style="aspect-ratio:16/9;object-position:70% 60%" loading="lazy"><div class="body"><span class="tag">On site</span><h3>Pacific Yard House on the Lake</h3><p>A full restaurant and bar on the water, a short walk from your site. Steaks, Gulf seafood, catfish, tacos and frozen margaritas. Open daily from 11 AM.</p><a class="more" href="restaurant.html">See the menu and hours</a></div></article>
<article class="card"><img src="assets/img/marina.jpg" alt="Covered boat slips at the marina" style="aspect-ratio:16/9" loading="lazy"><div class="body"><h3>Marina, beach and pool</h3><p>Launch straight onto Lake Livingston, relax on our beach, and swim or soak in the lakeside pool and hot tub. Kayak rentals, propane refills, a general store and laundry too.</p><a class="more" href="amenities.html">See all amenities</a></div></article>
</div></div></section>
<section class="section"><div class="wrap">
<div class="section-head"><p class="eyebrow">Things to do</p><h2>Life at the lake</h2></div>
<div class="grid">
<div class="mini"><h3>Saturday night bingo</h3><p>Join your neighbors for bingo at the resort on Saturday nights.</p></div>
<div class="mini"><h3>On the water</h3><p>Fishing, boating from the marina and kayaking, right from the resort.</p></div>
<div class="mini"><h3>Within an hour</h3><p>State parks, wineries, museums, groceries and more nearby.</p><p style="margin-top:8px"><a href="things-to-do.html" style="font-weight:600">See things to do</a></p></div>
<div class="mini"><h3>Polk County events</h3><p>Festivals, markets and local happenings around the county.</p><p style="margin-top:8px"><a href="https://www.polkcountyeconomicdevelopment.com/find-events" style="font-weight:600">See county events</a></p></div>
</div></div></section>
{CTA}
{NEWS}'''
page("index.html","On The Lake RV and Cabin Resort | Lake Livingston, Onalaska TX","Family-owned RV and cabin resort on Lake Livingston with its own beach, marina, lakeside pool and on-site restaurant, right off Hwy 190 W in Onalaska, Texas.","index.html",home)

# ---------------- AMENITIES ----------------
feat=[("marina","marina.jpg","Covered boat slips at the marina","Marina and boat launch","Launch straight onto Lake Livingston from our boat launches. Covered boat slips by the day or month, plus dry storage. Ask the office about rates."),
("pool","pool.jpg","Lakeside pool and hot tub at sunset","Lakeside pool and hot tub","Swim and soak with a view of the lake. Open daily 10 AM to 9 PM for registered guests."),
("beach","beach-rvs.jpg","Guests relaxing on the sandy beach below lakefront RV sites","Beach and lakefront","A sandy beach right on Lake Livingston. Set up a chair and an umbrella, wade in, and watch the sunset."),
("peninsula","peninsula.jpg","Grassy peninsula with benches, with water on both sides","The peninsula","Open green space with the lake on both sides. Find a bench, bring a fishing pole, and take in the view."),
("fish-cleaning","fish-cleaning.jpg","Covered fish cleaning table with a hose, at the water's edge beside the boat slips","Fish cleaning station","Clean your catch right at the water. A covered cleaning table with a hose, next to the boat slips."),
("clubhouse","clubhouse.jpg","Clubhouse with long tables, chairs and a kitchen","Clubhouse","A place to gather, play games and meet your neighbors, with long tables and a kitchen."),
("laundry","laundry.jpg","Laundry room with washers, dryers and a folding table","Laundry","Coin-operated washers and dryers for guests, with a table for folding."),
("restrooms","showers.jpg","Restroom and shower building","14 restrooms","Clean bathhouses checked every day, spread across the resort so there is always one close to your site."),
("kayak","kayak.jpg","A guest paddling an orange kayak on the lake","Kayak rentals","Paddle the shoreline at your own pace. Rent a kayak at the general store."),
("playground","playground.jpg","Swing set and wooden play fort on the grass","Playground","Swings and a play fort on the grass, near the marina and the bathhouse.")]
more=[("Wi-Fi","Wi-Fi internet across the resort."),("Picnic pavilion","Covered space for family meals and get-togethers."),("Firewood and ice","Sold at the office and general store."),("Pet friendly","Dogs, cats and birds welcome, with a pet area and pet waste stations."),("General store","Snacks, supplies, ice and resort gear."),("Saturday bingo","Bingo with your neighbors every Saturday night.")]
am=phero("marina.jpg","Amenities","Everything you need, right here at the lake","A beach, a marina, a lakeside pool and a restaurant on the water, all a short walk from your site.")+f'''
<section class="section"><div class="wrap">
<div class="grid wide" style="margin-bottom:24px">
<article class="card dark" id="restaurant" style="grid-column:1/-1"><img src="assets/img/restaurant.jpg" alt="Pacific Yard House on the Lake, seen from the water beside the marina" style="aspect-ratio:21/8;object-position:70% 55%" loading="lazy"><div class="body"><span class="tag">On site</span><h3>Pacific Yard House on the Lake</h3><p>A full restaurant and bar on the water, a short walk from your site. Steaks, Gulf seafood, catfish, tacos and frozen margaritas. Open daily from 11 AM.</p><a class="more" href="restaurant.html">See the menu and hours</a></div></article>
</div>
<aside class="onsite" id="propane"><div style="flex:1 1 320px"><span class="tag">For guests and the public</span><h2>Propane sales and refills</h2><p>We fill propane tanks on site, for guests and the public. Staying with us? Set your bottle outside your site and call the office: we pick it up, fill it and bring it back. Call {PHONE} for current prices.</p></div><a href="{TEL}">Call the office</a></aside>
<div class="grid wide">'''+"".join(f'<article class="card" id="{i}"><img src="assets/img/{img}" alt="{E(alt)}" loading="lazy"><div class="body"><h3>{t}</h3><p>{d}</p></div></article>' for i,img,alt,t,d in feat)+'''</div>
</div></section>
<section class="section tint"><div class="wrap"><div class="section-head"><h2>More on site</h2></div><div class="grid">'''+"".join(f'<div class="mini"><h3>{t}</h3><p>{d}</p></div>' for t,d in more)+'''</div><p class="fine">Pool hours, pets, boat trailers and more: see our <a href="policies.html">resort policies</a>.</p></div></section>
'''+CTA
page("amenities.html","Amenities | On The Lake RV and Cabin Resort","Beach, marina and boat launch, lakeside pool and hot tub, kayak rentals, propane refills, general store, laundry and an on-site restaurant on Lake Livingston.","amenities.html",am)

# ---------------- WAYS TO STAY ----------------
details={
"cabins":["Heat and air conditioning","Mini-fridge and microwave","Covered porch with patio table","Check-in 2 PM, check-out 11 AM"],
"rv-sites":["Concrete pad sites, pull-through and back-in","Full 30/50 amp electric with water and sewer hookups","Paved, easy access right off Hwy 190 W","Some sites right on the water"],
"glamping":["Furnished safari-style tents on our property","Queen bed, bunk beds and a coffee station","Run and booked by our partner, Branch Out Glamping"],
"tent-sites":["Near the water, the beach and bathhouses","Picnic tables at the sites","Check-in 12 PM, check-out 11 AM","A short walk to the restaurant"],
"long-term":["Monthly rates from $450","Monthly boat slips and dry storage available","Great for snowbirds and travel workers","Call the office to check availability"],
}
rows=""
for i,t,img,alt,d,pr,pn,lk in STAYS:
    extra=""
    if i=="glamping":
        extra='<div class="thumbs"><img src="assets/img/glamp-in1.jpg" alt="Inside a glamping tent: queen bed, dresser and coffee station" loading="lazy"><img src="assets/img/glamp-in2.jpg" alt="Inside a glamping tent: bunk beds and fresh towels" loading="lazy"></div>'
        btn='<a class="btn btn-navy" href="index.html#book" data-branchout>Book glamping</a>'
    elif i=="long-term":
        btn=f'<a class="btn btn-navy" href="{TEL}">Call {PHONE}</a>'
    else:
        btn='<a class="btn btn-gold" href="index.html#book">Stay with us</a>'
    rows+=f'''<div class="stay-row" id="{i}"><div><img class="main" src="assets/img/{img}" alt="{E(alt)}" loading="lazy">{extra}</div>
<div><h2 style="margin-bottom:12px">{t}</h2><p class="lead">{d}</p><ul>{"".join(f"<li>{x}</li>" for x in details[i])}</ul>
{f'<p class="price">{pr}</p>' if pr else ''}<p class="price-note">{pn}</p><div class="btns">{btn}</div></div></div>'''
pol=[
("Check-in","RVs and tents 12 PM. Cabins 2 PM. Early check-in may be available; check with the office."),
("Check-out","11 AM. Late check-out may be available, except for cabins; check with the office."),
("Quiet time","10 PM to 8 AM."),
("Site occupancy","Each site includes 4 people, not counting children under 4. Extra people are $5 per person, per day, up to 6 people per site."),
("Visitors","Visitors register at the office: $5 per person, per day. They may stay overnight as long as the site stays within 6 people. No fee for children under 4."),
("Vehicles","One vehicle per site; extra vehicles have a charge. No driving or parking on the grass or unpaved areas. Boat, box, utility and carry-on trailers go in the overflow parking area."),
("Wristbands","Please wear your wristband at all times. It helps our team know who our registered guests are."),
("Children","Parents are responsible for their children at all times. Minors must be on their site, or with an adult, after 9 PM."),
("Speed limit","5 mph. Please watch for children."),
("Safety","No clotheslines, ropes or wires. No weapons, firearms or fireworks. Only licensed drivers may drive in the resort, golf carts and ATVs included, and vehicles need front and rear lights."),
("Pets","Dogs, cats and birds are welcome, but not in resort buildings or the pool area. More than 2 pets per site needs management approval. Keep pets on a leash of 6 feet or less and never leave them outside alone. Please pick up after your pet; there is a pet area and several pet waste stations."),
("Courtesy","Keep conversation, radios, TVs and music low. No generators. Please keep language family friendly."),
("Bathhouses, laundry and clubhouse","Cleaned and checked daily. If something needs attention, please let the office know. Washers and dryers are in the laundry room."),
("Pool and hot tub","For registered guests only, open daily 10 AM to 9 PM. No lifeguard on duty; children under 12 need an adult. No glass or food. Wristbands required."),
("Trash","Use the dumpster, or leave bagged trash at the end of your site (or outside your cabin by the road) for pickup from 8 to 11 AM daily. No batteries, paint, tires or hazardous materials. Please don't leave trash out overnight."),
("Propane","Propane is sold on site. Call the office, set your bottle outside your site, and we'll pick it up, fill it and bring it back."),
("Nature","Please respect the animals, trees and bushes, and leave our turtles in their natural habitat."),
("Camping units","Fully self-contained RVs or tents only. No sleeping in self-contained boats."),
("Washing your rig","Allowed with office approval for $10 ($20 without approval first)."),
("Sewer hoses","Must not leak, and must be kept up off the grass."),
("Keeping your site","No rugs or mats on the grass. Keep yard art, decorations and temporary fencing to a minimum, and move them the night before your mowing day (ask the office for the schedule)."),
("Smoking and flames","No smoking, candles or open flame. Smoking is not allowed in any building, bathhouses included."),
("Cancellations","14 days or less before arrival: the full amount is kept. Earlier: only the 20% deposit is kept. No refunds for leaving early."),
]
ws=phero("aerial.jpg","Ways to stay","Pick your spot by the lake","Cabins, RV sites, tent sites, glamping and long-term stays, all minutes from the water.")+'''
<section class="section"><div class="wrap">
<div class="section-head"><h2>Starting rates</h2><p class="lead">Off season runs Nov 1 to Feb 28 and peak season Mar 1 to Oct 31. Weekends and holidays may cost more.</p></div>
<div class="table-scroll"><table class="rates"><thead><tr><th scope="col">Stay</th><th scope="col">Off season (Nov 1 to Feb 28)</th><th scope="col">Peak season (Mar 1 to Oct 31)</th></tr></thead><tbody>
<tr><td>RV sites</td><td>From $56 / night</td><td>From $60 / night</td></tr>
<tr><td>Cabins</td><td>From $135 / night</td><td>From $181 / night</td></tr>
<tr><td>Tent sites</td><td colspan="2">From $30 / night</td></tr>
<tr><td>Long-term stays</td><td colspan="2">From $450 / month</td></tr>
<tr><td>Glamping</td><td colspan="2">Booked through Branch Out Glamping</td></tr>
</tbody></table></div>
'''+rows+'''</div></section>
<section class="section tint" id="policies"><div class="wrap split top">
<div><p class="eyebrow">Before you arrive</p><h2 style="margin-bottom:12px">Resort policies</h2><p class="lead">Please read our guidelines and full terms and conditions before you book, including cancellations, vehicles, pets and the pool.</p><div class="btns"><a class="btn btn-navy" href="policies.html">Read all policies and terms</a></div></div>
<div class="grid">'''+"".join(f'<div class="mini"><h3>{t}</h3><p>{d}</p></div>' for t,d in pol if t in ("Check-in","Check-out","Quiet time","Cancellations"))+'''</div>
</div></section>
'''+CTA
page("ways-to-stay.html","Ways to Stay and Rates | On The Lake RV and Cabin Resort","Cabins from $135, RV sites from $56, tent sites from $30 and long-term stays from $450 a month on Lake Livingston. Rates, details and resort policies.","ways-to-stay.html",ws)

# ---------------- POLICIES ----------------
jump=[("guidelines","Guidelines"),("terms","Terms and conditions"),("cancellations","Cancellations"),("vehicle-guidelines","Vehicles"),("pets","Pets"),("pool-hot-tub","Pool and hot tub")]
pp=phero("aerial.jpg","Ways to stay · Policies","Resort policies, terms and conditions","Everything you agree to when you stay with us. Please read it before you book, and ask the office if you have any questions.")+'''
<section class="section" style="padding-top:40px"><div class="wrap">
<nav class="jump" aria-label="On this page">'''+"".join(f'<a href="#{i}">{t}</a>' for i,t in jump)+'''</nav>
<div id="guidelines" class="section-head" style="margin-top:32px"><h2>Guidelines for everyone's safety and enjoyment</h2><p class="lead">When you're here, you're home; you're family; you're part of our community. These guidelines help every guest rest, relax and enjoy a safe, clean and peaceful stay.</p></div>
<div class="grid">'''+"".join(f'<div class="mini"><h3>{t}</h3><p>{d}</p></div>' for t,d in pol if t!="Cancellations")+'''</div>
<div class="fine"><p><strong>All rules are in place for your safety and comfort and will be enforced.</strong> The campground is not responsible for damage to your property; please keep vehicles and storage on your RV locked at all times. Campers and their guests are responsible for any injury or accident they are involved in. We reserve the right to refuse service to anyone. Violating resort rules or objectionable conduct may result in removal from the park without refund, at the discretion of management.</p></div>
</div></section>
<section class="section tint" id="terms"><div class="wrap">
<div class="section-head"><h2>Terms and conditions</h2><p class="lead">These terms apply to every reservation and every guest and visitor at On The Lake RV and Cabin Resort.</p></div>
<div class="terms">'''+render_terms()+'''</div>
<p class="fine">Thank you for being part of our community and helping us make On The Lake RV &amp; Cabin Resort a great place for everyone. If you have any questions, don't hesitate to ask the office at {PHONE}. We hope you enjoy your stay!</p>
</div></section>'''+CTA
page("policies.html","Policies, Terms and Conditions | On The Lake RV and Cabin Resort","Resort guidelines and full terms and conditions for On The Lake RV and Cabin Resort: cancellations, check-in, vehicles, pets, pool, quiet hours and more.","policies.html",pp)

# ---------------- GALLERY ----------------
gal=[("aerial.jpg","Aerial view of the resort, the marina and the Hwy 190 bridge across Lake Livingston"),("sunset.jpg","Sunset over Lake Livingston"),("shoreline.jpg","The lakefront with picnic tables"),("marina.jpg","Covered boat slips at the marina"),("pool.jpg","Lakeside pool and hot tub at sunset"),("restaurant.jpg","Pacific Yard House on the Lake"),("cabin2.jpg","Cabin 2 with its covered porch"),("beach-rvs.jpg","The beach below the lakefront RV sites"),("tent.jpg","Tent sites among the pines"),("kayak.jpg","Kayaking on the lake"),("playground.jpg","The playground"),("glamp-row.jpg","Glamping tents on the property")]
g=phero("sunset.jpg","Gallery","Life on Lake Livingston","A look around the resort: the lake, the marina, the pool and the places you'll stay.")+'<section class="section"><div class="wrap"><div class="gallery">'+"".join(f'<button type="button" aria-label="Enlarge: {E(a)}"><img src="assets/img/{f}" alt="{E(a)}" loading="lazy"></button>' for f,a in gal)+'</div></div></section><dialog class="lightbox" id="lightbox" aria-label="Photo"><button class="close" type="button">Close</button><img src="" alt=""><p></p></dialog>'+CTA
page("gallery.html","Photo Gallery | On The Lake RV and Cabin Resort","Photos of On The Lake RV and Cabin Resort on Lake Livingston: the lakefront, marina, pool, cabins, campsites and sunsets.","gallery.html",g)

# ---------------- THINGS TO DO ----------------
C=[["resort","At the resort"],["lake","On the lake"],["out","Outdoors and parks"],["hist","History and museums"],["town","Shopping, food and nightlife"],["wine","Wineries and farms"],["need","Groceries and visitor info"]]
FL={"resort":"At the resort","lake":"On the lake","out":"Outdoors","hist":"History","town":"Shopping","wine":"Wineries","need":"Groceries and visitor info"}
A=[
["resort","Saturday night bingo","Grab a card and join your neighbors for bingo at the resort on Saturday nights.","At the resort",""],
["resort","Fishing, boating and kayaks","Keep your boat in a marina slip, rent a kayak at the office, or fish from the shore of the peninsula.","At the resort",""],
["need","Brookshire Brothers","Full grocery store with a pharmacy, just down Hwy 190 in Onalaska. Stock up on the way in.","Under 5 min · on Hwy 190","https://www.brookshirebrothers.com/"],
["need","Visit Livingston","The local tourism office, with visitor guides, maps and area listings. (936) 327-3656.","About 25 min · 19 mi","https://visitlivingstontexas.com/"],
["need","Polk County events","Festivals, markets and community events around the county, in one calendar.","Online","https://www.polkcountyeconomicdevelopment.com/find-events"],
["lake","Lake Livingston State Park","Swim, fish, hike and bike shaded trails, or rent a canoe on the south end of the lake. Climb the observation tower for the view.","About 30 min · 20 mi","https://tpwd.texas.gov/state-parks/lake-livingston"],
["lake","Lake Livingston Adventures","Guided fishing charters for white bass, hybrid striper and catfish on Lake Livingston.","On the lake","https://www.lakelivingstonadventures.com/"],
["lake","Fishing Addiction Guide Service","Licensed, full-time fishing guides working Lake Livingston and Lake Conroe.","On the lake","https://www.fishinaddictionguideservice.com/"],
["lake","The Lake Life Rental Co.","Boat and jet ski rentals, delivered to the water so you can spend the day on the lake.","About 25 min · delivery available","https://thelakeliferentalco.com/"],
["lake","Wolf Creek Park","Lakeside park near Coldspring with a swimming beach, boat ramps, fishing and nature trails.","About 35 min · 25 mi","https://trinityra.org/recreation/wolf_creek_park.php",1],
["out","Sam Houston National Forest","More than 160,000 acres of pine forest with the Lone Star Hiking Trail and lakes. The closest entry is Double Lake Recreation Area, with a swimming beach and canoe rentals.","About 40 min · 30 mi","https://www.fs.usda.gov/r08/texas/recreation/sam-houston-national-forest"],
["out","Huntsville State Park","A lake in the piney woods with paddling, swimming, and over 20 miles of hiking and biking trails.","About 50 min · 42 mi","https://tpwd.texas.gov/state-parks/huntsville"],
["out","Heritage Park","Historic Locomotive #5 and the Jonas Davis Log Cabin in Livingston, with a shady picnic area.","About 25 min · 19 mi","https://visitlivingstontexas.com/254365_2"],
["out","Matthews Street Park","Livingston's city pool, tennis courts, a walking trail and picnic spots.","About 25 min · 19 mi","https://visitlivingstontexas.com/matthewsstreetpark"],
["hist","Polk County Memorial Museum","Local history and Alabama-Coushatta and Native American exhibits in downtown Livingston.","About 25 min · 19 mi","https://www.polkcountymemorialmuseum.com/"],
["hist","Sam Houston Memorial Museum","Sam Houston's own homestead in Huntsville, with his home, law office and museum galleries.","About 40 min · 33 mi","https://samhoustonmemorialmuseum.com/"],
["hist","Texas Prison Museum","The story of the Texas prison system, told in the town that is home to its headquarters.","About 40 min · 35 mi","https://www.txprisonmuseum.org/"],
["hist","H.E.A.R.T.S. Veterans Museum","Personal stories and artifacts honoring Texas veterans from every era.","About 40 min · 35 mi","https://w.heartsmuseum.com/index.html"],
["hist","Sam Houston Statue Visitor Center","Stand under the 67-foot statue of Sam Houston beside I-45 and browse the gift shop.","About 45 min · 38 mi","https://www.huntsvilletexas.com/148/Sam-Houston-Statue-Visitor-Center"],
["town","Historic Downtown Livingston","Local shops, restaurants and a park in a walkable Main Street district.","About 25 min · 19 mi","https://www.visitlivingstontexas.com/303240_2"],
["town","Livingston Trade Days","Outdoor market at Pedigo Park with vendors, antiques and food on select weekends.","About 25 min · 19 mi","https://visitlivingstontexas.com/tradedays"],
["town","Johnson's Rock Shop","A family-run shop full of crystals, gemstones, fossils and lapidary supplies. Cash or check only.","About 25 min · 19 mi","https://www.johnsonrockshop.com/"],
["town","Across the Tracks","Live local music in Livingston, with a bring-your-own-beverage policy.","About 25 min · 19 mi","https://acrossthetracksmusic.com/"],
["town","Naskila Casino","Gaming run by the Alabama-Coushatta Tribe of Texas, east of Livingston. 21 and over.","About 45 min · 37 mi","https://www.naskila.com/"],
["wine","Teysha Vineyard","Family-owned vineyard pouring Texas wines, just west of the lake near Dodge.","About 25 min · 18 mi","https://www.teyshavineyard.com/"],
["wine","Tempe Creek Vineyard & Farms","Wine tasting, farm animals and an event venue in the country near Livingston.","About 25 min · 20 mi","https://tempecreekvineyard.com/"],
["wine","Double Creek Farm","Pumpkin patch in fall and cut-your-own Christmas trees in winter, with hayrides and games.","About 30 min · 22 mi","https://doublecreektreefarm.com/"],
]
def card(a):
    fav='<span class="tag">Local favorite</span>' if len(a)>5 else ''
    link=f'<a class="more" href="{E(a[4])}" target="_blank" rel="noopener">Visit website<span class="skip"> (opens in a new tab)</span></a>' if a[4] else ''
    return f'<article class="card"><div class="body">{fav}<h3>{E(a[1])}</h3><p>{E(a[2])}</p><span class="time">{E(a[3])}</span>{link}</div></article>'
cats="".join(f'<section class="cat" data-c="{c}"><h2>{n}</h2><div class="grid">'+"".join(card(a) for a in A if a[0]==c)+'</div></section>' for c,n in C)
td=phero("shoreline.jpg","Onalaska, Texas · Lake Livingston","Things to do at the lake and nearby","Most of the fun is right here on the water. When you want to explore, piney-woods parks, wineries, museums and a historic downtown are all within an hour of your site.")+f'''
<section class="section" style="padding-top:48px"><div class="wrap">
<aside class="onsite"><div style="flex:1 1 320px"><span class="tag">On site</span><h2>Pacific Yard House on the Lake</h2><p>Start with dinner right here. Steaks, seafood, tacos and margaritas on a waterfront patio, a short walk from your site. Open daily from 11 AM · (936) 646-5511.</p></div><a href="restaurant.html">See the menu and hours</a></aside>
<div class="filters" id="filters" role="group" aria-label="Filter things to do"><button type="button" data-c="all" aria-pressed="true">All</button>{"".join(f'<button type="button" data-c="{c}" aria-pressed="false">{FL[c]}</button>' for c,_ in C)}</div>
{cats}
<p class="fine">Drive times are approximate from On The Lake RV Resort, {ADDR}. Hours and seasons vary, so check each attraction's website before you go.</p>
</div></section>'''+CTA
page("things-to-do.html","Things to Do near Lake Livingston | On The Lake RV and Cabin Resort","Things to do at the resort and within an hour: Lake Livingston State Park, Sam Houston National Forest, Huntsville museums, wineries, Livingston shops and more.","things-to-do.html",td)

# ---------------- RESORT MAP ----------------
rm=phero("aerial.jpg","Resort map and directions","Easy to find, easy to pull in","We're right on US Hwy 190 West in Onalaska, on a peninsula where the highway crosses Lake Livingston.")+f'''
<section class="section" id="map"><div class="wrap split top">
<div><h2 style="margin-bottom:12px">Resort map</h2><p class="lead">The resort sits on its own peninsula off Hwy 190. The office, restaurant, marina, pool, beach and clubhouse are all on the water, with RV sites, cabins and tents spread through the trees.</p>
<div class="mini" style="margin-bottom:14px"><h3>RV sections</h3><p><strong>Bridgepark</strong> sites 1 to 17, by the entrance. <strong>Tall Timbers</strong> sites 18 to 73, in the pines. <strong>Surfside</strong> sites 75 to 104, near the beach. <strong>Deluxe patio</strong> sites 8, 18, 21, 22, 85, 86, 91 and 97.</p></div>
<div class="mini" style="margin-bottom:14px"><h3>Cabins and tents</h3><p>Rustic cabins C1 to C10. Tent sites R1 to R3. Glamping tents T114 to T117.</p></div>
<div class="mini"><h3>Around the resort</h3><p>Beach, picnic pavilion, clubhouse, pool and spa, fish cleaning station, marina and boat ramps, play area, dog park and pet walk, bathhouses, laundry and propane.</p></div>
<p style="margin-top:18px"><a href="assets/img/resort-map-large.jpg" style="font-weight:600">Open the full-size map</a></p></div>
<div><a href="assets/img/resort-map-large.jpg"><img class="rounded" src="assets/img/resort-map.jpg" alt="Resort map showing the beach, marina, office and restaurant, pool, clubhouse, RV site sections Bridgepark, Tall Timbers and Surfside, cabins, tents and the entrance from US 190" width="1400" height="1461" loading="lazy"></a></div>
</div></section>
<section class="section tint" id="directions"><div class="wrap split top">
<div><p class="eyebrow">Directions</p><h2 style="margin-bottom:16px">Getting here</h2>
<p class="lead">The drive in is paved and easy, straight off the highway, with no narrow back roads to navigate with your rig or boat.</p>
<div style="display:flex;flex-direction:column;gap:14px;margin:0 0 26px">
<div class="mini"><h3>From Houston</h3><p>Take I-69 / US-59 north to Livingston, then US-190 west to Onalaska.</p></div>
<div class="mini"><h3>From Huntsville and I-45</h3><p>Take US-190 east toward Livingston and cross Lake Livingston to Onalaska.</p></div>
<div class="mini"><h3>Our address</h3><p>{ADDR}</p></div>
</div>
<div class="btns"><a class="btn btn-navy" href="{GMAPS}">Get directions in Google Maps</a><a class="btn btn-line" href="{TEL}">Call {PHONE}</a></div></div>
<iframe class="map-frame" title="Map showing On The Lake RV Resort on US Hwy 190 West in Onalaska" src="https://www.google.com/maps?q=15152+US+Hwy+190+W,+Onalaska,+TX+77360&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div></section>'''+CTA
page("resort-map.html","Resort Map and Directions | On The Lake RV and Cabin Resort","Find On The Lake RV and Cabin Resort at 15152 US Hwy 190 West, Onalaska, TX: an easy, paved drive in right off the highway on Lake Livingston.","resort-map.html",rm)

# ---------------- RESTAURANT ----------------
M=[["Starters",["Crispy pork belly bites","Bacon-wrapped shrimp","Boudin balls","Peel-and-eat shrimp","Chips and queso, fried pickles"]],
["Steaks and plates",["12 oz ribeye","Bacon-wrapped filet","Bacon-wrapped pork chops","Bourbon-glazed salmon","Creole blackened redfish"]],
["From the water",["Fried catfish","Catfish and shrimp platter","Shrimp and grits","Shrimp or catfish po'boy"]],
["Tacos and flatbreads",["Birria tacos","Brazilian steak tacos","Caribbean jerk and fish tacos","Six flatbreads, from The Classic to The Loaded Cowboy"]],
["Burgers, pasta and salads",["Smoke House and Jamin burgers","Shrimp Alfredo, steak pasta","Seared tuna and steak salads"]],
["Drinks and desserts",["Frozen house margaritas","Pacific Ranch Water, The Lake Escape","Wine and bucket beer specials","Key lime pie, bread pudding, cobbler"]],
["For the kids",["Chicken tenders","Mac and cheese","Sliders and grilled cheese"]]]
H=[["Monday","11 AM – 9 PM"],["Tuesday","11 AM – 9 PM"],["Wednesday","11 AM – 9 PM"],["Thursday","11 AM – 9 PM"],["Friday","11 AM – 10 PM"],["Saturday","11 AM – 10 PM"],["Sunday","11 AM – 8 PM"]]
TOAST="https://www.toasttab.com/local/order/pacific-yard-house-on-the-lake-15152-hwy-190-west"
rs=f'''<section class="page-hero"><img src="assets/img/restaurant.jpg" alt=""><div class="wrap"><p class="eyebrow">On site at On The Lake RV and Cabin Resort</p><h1>Pacific Yard House on the Lake</h1>
<p>Dinner is a short walk from your site. Our on-site restaurant is an upscale Texas roadhouse with steaks, Gulf shrimp and catfish, tacos and frozen margaritas, served on a patio right off the water.</p>
<div class="btns"><a class="btn btn-gold" href="{TOAST}" target="_blank" rel="noopener">Order online</a><a class="btn btn-line-w" href="https://pacificyardhouse.com/menu/onalaska" target="_blank" rel="noopener">See the full menu</a></div></div></section>
<div class="facts"><div class="wrap">
<div><b>4.6 ★</b><span>Google rating</span></div>
<div><b>Open daily</b><span>From 11 AM, see hours below</span></div>
<div><b><a href="tel:+19366465511">(936) 646-5511</a></b><span>Call for a table or to-go</span></div>
<div><b>Walk over</b><span>Right here on the resort</span></div>
</div></div>
<section class="section"><div class="wrap">
<div class="section-head"><h2>Menu highlights</h2><p class="lead">A full kitchen and bar with something for everyone, kids included. The menu changes, so <a href="https://pacificyardhouse.com/menu/onalaska" target="_blank" rel="noopener">see the full lake menu online</a>.</p></div>
<div class="grid">{"".join(f'<article class="card"><div class="body"><h3>{m[0]}</h3><ul>{"".join(f"<li>{E(i)}</li>" for i in m[1])}</ul></div></article>' for m in M)}</div>
</div></section>
<section class="section tint"><div class="wrap split top">
<div><h2 style="margin-bottom:12px">Hours</h2><p class="lead">Kitchen hours can change with the season. Call ahead on holidays.</p>
<table class="hours" id="hours">{"".join(f"<tr><td>{d}</td><td>{h}</td></tr>" for d,h in H)}</table></div>
<div><img class="rounded" src="assets/img/restaurant.jpg" alt="Pacific Yard House on the Lake, seen from the water beside the marina" style="aspect-ratio:4/3" loading="lazy">
<p class="fine">Pacific Yard House on the Lake, 15152 US Hwy 190 W, Onalaska TX 77360 · (936) 646-5511 · <a href="https://pacificyardhouse.com" target="_blank" rel="noopener">pacificyardhouse.com</a>. Pacific Yard House is independently operated. Hours and menu are subject to change.</p></div>
</div></section>'''+CTA
page("restaurant.html","Pacific Yard House on the Lake | On The Lake RV and Cabin Resort","Pacific Yard House, the waterfront restaurant and bar at On The Lake RV Resort: steaks, seafood, tacos and margaritas on Lake Livingston. Open daily from 11 AM.","restaurant.html",rs)

# 404
nf=phero("sunset.jpg","Page not found","This page drifted off","Let's get you back to the lake.")+'<section class="section"><div class="wrap"><div class="btns"><a class="btn btn-navy" href="index.html">Go to the home page</a><a class="btn btn-line" href="ways-to-stay.html">See ways to stay</a></div></div></section>'
page("404.html","Page not found | On The Lake RV and Cabin Resort","Page not found.","",nf)
print("ok")
