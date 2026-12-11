"""The 1% box shown first on every blog post: how the 1% savings applies to that post's topic.

Keyed by post slug. Each value is one or two sentences of plain text. The builder adds the
fixed closing line about commissions being negotiable. Figures use the $750,000 example sale:
1% Club fee $7,500, against $37,500 at a 5% total commission, so $30,000 more stays with the seller.
"""

BOXES = {
"1031-timelines-and-identification-rules":
 "The commission is paid from exchange proceeds. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, which leaves $30,000 more with your intermediary to buy the replacement property inside the 45 and 180 days.",
"ab-1482-rent-caps-and-just-cause":
 "Rent caps limit how fast a rental's income can grow, so the cost of selling it matters more to your return. On a $750,000 example rental sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more of your equity kept.",
"adus-in-california":
 "An ADU can add value, and the fee when you sell is charged on that value too. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%. That $30,000 difference could pay for a good share of the plans, permits or upgrades that make an ADU work.",
"agency-disclosure":
 "The agency disclosure tells you who your agent works for; the listing agreement tells you what it costs. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so the same full service leaves $30,000 more with you.",
"building-permits-in-sacramento":
 "Permits cost money up front and make a home easier to sell. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%. The $30,000 you keep can go toward permitting old work before you list.",
"buyer-agent-agreements":
 "Buyers may now ask sellers to help pay their agent, so the listing fee matters even more. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, which leaves $30,000 more to work with when an offer asks for buyer-agent help.",
"buyer-closing-costs-in-california":
 "If you are selling a home to buy the next one, the fee on your sale decides how much cash you bring to these closing costs. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for your next closing.",
"buying-a-duplex-to-fourplex-with-fha":
 "Many owner-occupant buyers of a small multi-unit building are selling a home to do it. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more toward the down payment and the reserves FHA requires on three and four units.",
"buying-and-selling-at-the-same-time":
 "When the sale funds the purchase, every dollar of fee comes out of the next down payment. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the next home, and more room to make a strong offer.",
"buying-in-a-55-and-older-community":
 "Most buyers in these communities are selling a long-time home first. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more to put toward the new home or keep in savings.",
"calhfa-first-time-buyer-programs":
 "Sellers who accept a CalHFA buyer still pay the listing fee at closing. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so a seller keeps $30,000 more and has room to help with a first-time buyer's closing costs if it makes the deal work.",
"california-property-tax-breaks":
 "Property tax breaks lower what you pay every year you own. The 1% lowers what you pay the day you sell: on a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so you keep $30,000 more.",
"california-real-estate-withholding":
 "Withholding is a prepayment of tax, not an extra cost; the commission is a real cost of sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more of your proceeds stays with you.",
"california-requirements-before-you-sell":
 "Bracing a water heater and installing alarms cost little; the listing fee is the biggest cost you choose. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for you after the required items are done.",
"cash-flow-math-for-a-rental":
 "Selling costs come straight out of a rental's total return. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%. Over the life of an investment, that $30,000 can matter as much as several years of cash flow.",
"comparing-offers":
 "Compare offers by what you keep, not just the price. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so every offer nets you $30,000 more than the same offer would at 5%.",
"contingency-removal-and-notice-to-perform":
 "Deadlines decide whether a sale closes; the fee decides what you keep when it does. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for you at closing.",
"death-on-the-property-disclosure":
 "Many homes with this disclosure are being sold by a family after a loss, and the fee comes out of what the family receives. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the family.",
"decline-in-value-review":
 "A decline-in-value review can lower your tax bill each year you own. When you sell, the fee is the bigger number: on a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so you keep $30,000 more.",
"depreciation-and-recapture-on-a-rental":
 "The commission is a selling expense that reduces your gain, but it also reduces your cash. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more in proceeds, even after accounting for a slightly larger taxable gain.",
"down-payment-options":
 "For move-up and downsizing buyers, the down payment usually comes from the sale of the current home. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more toward your next down payment.",
"earnest-money-deposit":
 "The deposit is credited to the buyer at closing; the commission is paid by the seller from proceeds. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so the seller keeps $30,000 more.",
"earthquake-and-flood-insurance":
 "Earthquake and flood coverage add to the yearly cost of owning; the fee is a one-time cost when you sell. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for you.",
"earthquake-safety-disclosure":
 "A seismic retrofit costs money, and documenting one helps a sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%. The $30,000 you keep can go toward bracing and bolting before you list.",
"energy-rebates-and-efficiency-upgrades":
 "Rebates trim the cost of an upgrade by a few thousand dollars. The 1% does more when you sell: on a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so you keep $30,000 more.",
"escrow-explained":
 "The commission shows up on your escrow settlement statement as one of the largest lines. On a $750,000 example sale, it is $7,500 as a 1% Club member instead of $37,500 at 5%: $30,000 more on your final statement.",
"fha-or-conventional":
 "Putting 10% or more down changes the math on both loans, and sellers who are also buying often fund the down payment from their sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more toward that down payment.",
"firpta-withholding":
 "FIRPTA withholding is a tax prepayment held at closing; the commission is a cost you do not get back. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more of the proceeds is yours.",
"fixed-or-adjustable-rate":
 "A larger down payment lowers the payment on either a fixed or an adjustable loan. If you are selling to buy, the 1% Club fee on a $750,000 example sale is $7,500 instead of $37,500 at 5%: $30,000 more toward your next home.",
"foundation-problems-signs-and-fixes":
 "An engineer's report and a permitted repair help a home with foundation history sell. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%. The $30,000 you keep can go toward the evaluation and repair before you list.",
"heating-and-cooling-replacement":
 "A new furnace or heat pump is one of the bigger repairs an owner faces. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, and that $30,000 difference can go toward a new system before you sell.",
"home-inspection-guide":
 "In the 1% Club, the seller orders and pays for the home inspection before listing; it is not part of the 1%. On a $750,000 example sale, the fee is $7,500 instead of $37,500 at 5%, so the $30,000 kept far outweighs the cost of the reports.",
"home-warranties":
 "A seller-paid home warranty is a small, optional cost of selling. The fee is the large one: on a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, which leaves $30,000 more with you.",
"homeowners-insurance-in-california":
 "Insurance protects the home's value; the fee decides how much of it you keep when you sell. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for you.",
"how-to-hold-title-in-california":
 "How you hold title affects taxes and who inherits; the fee affects what everyone receives at a sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the owners.",
"how-to-price-your-home":
 "The price decides what a buyer pays; the fee decides what you keep. At the same $750,000 example price, the 1% Club fee is $7,500 instead of $37,500 at 5%, so you keep $30,000 more without asking a dollar more.",
"how-to-sell-your-home-step-by-step":
 "Every step in this timeline is part of a full-service sale. On a $750,000 example sale, the 1% Club fee for all of it is $7,500, against $37,500 at a 5% total commission: $30,000 more for you.",
"investment-property-insurance":
 "Landlord insurance is part of a rental's yearly cost; the fee is the cost when you sell or exchange it. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more toward the next property.",
"lead-based-paint-disclosure":
 "Older homes often come with repair and disclosure costs. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so you keep $30,000 more to cover what an older home needs.",
"lower-your-home-bills-sacramento":
 "Utility discounts save a little every month. The 1% saves a lot at once: on a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission.",
"medicare-advantage-or-medigap":
 "Choosing the right Medicare plan saves money every year. If you sell a home, the fee is a much larger single choice: on a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission.",
"megans-law-notice":
 "The Megan's Law notice is a standard line in every California purchase contract; the fee is the cost you choose. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the seller.",
"mello-roos-and-special-assessments":
 "Mello-Roos adds to a home's yearly cost, which buyers weigh when they make offers. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so the seller keeps $30,000 more even if the special tax trims the price.",
"mold-and-water-damage":
 "Water damage and mold repairs can be expensive, and fixing them with records helps a sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%. The $30,000 you keep can cover remediation before you list.",
"mortgage-insurance-and-when-it-ends":
 "Twenty percent down avoids private mortgage insurance on a conventional loan. If you are selling to buy, the 1% Club fee on a $750,000 example sale is $7,500 instead of $37,500 at 5%: $30,000 more toward reaching that 20%.",
"moving-checklist-for-sellers":
 "Moving costs come out of the same proceeds as the fee. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the move and the next home.",
"natural-hazard-disclosure":
 "The Natural Hazard Disclosure report costs a little; the listing fee costs a lot more. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so the seller keeps $30,000 more.",
"one-percent-versus-five-percent-at-every-price":
 "This guide is the 1% in numbers: at every price, the 1% Club keeps 4% of the sale price with you against a 5% example. On a $750,000 example sale, that is $7,500 instead of $37,500: $30,000 more.",
"parent-child-transfers-proposition-19":
 "If the family sells instead of moving in, the fee comes out of every heir's share. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the family to divide.",
"pay-less-for-prescriptions-on-medicare":
 "Saving on prescriptions and saving on a home sale work the same way: know the numbers and do not pay more than you have to. On a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission.",
"pest-inspection-section-1-section-2":
 "In the 1% Club, the seller orders and pays for the termite report before listing; it is not part of the 1%. On a $750,000 example sale, the fee is $7,500 instead of $37,500 at 5%. The $30,000 kept can cover Section 1 repairs many times over.",
"preliminary-title-report":
 "The preliminary title report shows the liens that get paid from your proceeds; the fee is paid from them too. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more left after payoffs.",
"preparing-and-staging-your-home":
 "Preparation costs money. The fee does not have to. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, and the $30,000 difference covers cleaning, paint and staging many times over.",
"prequalification-preapproval-and-loan-approval":
 "If you are selling a home to buy the next one, the fee on your sale changes how much you bring to the purchase. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more toward your next down payment.",
"price-reductions":
 "A lower fee gives you room to price competitively and still net more. At $735,000, the 1% Club fee is $7,350, and you would still keep about $15,000 more than selling at $750,000 with a 5% commission.",
"property-tax-postponement":
 "When a home with postponed taxes sells, the postponed amount and the fee both come out of the proceeds. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for you or your heirs.",
"proposition-13-basics":
 "Long-time owners keep low property taxes until they sell, and then the fee matters. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so you keep $30,000 more of the value you built.",
"protect-your-savings-from-scams":
 "Protecting your savings includes the biggest transaction most people make. On a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission, and wire instructions should always be confirmed by phone with the escrow company.",
"questions-to-ask-about-a-listing-fee":
 "These eight questions show what a listing fee buys. In the 1% Club, the answer is full service for 1%: on a $750,000 example sale, $7,500 instead of $37,500 at 5%, so you keep $30,000 more.",
"rate-locks-points-and-lender-credits":
 "Cash from your sale can buy down your next rate. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more, which could pay for points on your next loan.",
"renovation-loans":
 "Renovation buyers widen the pool for a home that needs work. If you sell one, the 1% Club fee on a $750,000 example sale is $7,500 instead of $37,500 at 5%: $30,000 more even if the home sells as a fixer.",
"rent-back-after-closing":
 "A rent-back lets you stay after closing while the proceeds are already yours. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more in hand while you plan the move.",
"repairs-before-you-sell":
 "Repairs are an investment you choose; the listing fee does not have to be a big one. On a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission, money that can pay for the repairs that matter.",
"required-minimum-distributions":
 "RMDs and a home sale can land in the same tax year. A lower selling cost keeps more of the proceeds with you: on a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission.",
"responding-to-a-repair-request":
 "Repair credits come out of your proceeds, and a lower fee leaves room for them. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 that covers a lot of repairs.",
"reverse-mortgages-explained":
 "Selling and moving to a less expensive home is one alternative to a reverse mortgage. On a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission, which adds to what you have for the next chapter.",
"roof-types-lifespans-and-replacement":
 "A roof near the end of its life can cost a sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, and the $30,000 you keep can go toward a roof repair or replacement before you list.",
"save-on-gas-and-groceries":
 "Everyday savings add up over a year. The largest single saving most households ever make is on a home sale: on a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission.",
"security-deposits-in-california":
 "Tenant deposits transfer with a rental when it sells; the fee comes out of the seller's proceeds. On a $750,000 example rental sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the owner.",
"seller-closing-costs-in-california":
 "Transfer taxes and title charges are set by the county, the city and the title company. The commission is the cost you can choose: on a $750,000 example sale, $7,500 as a 1% Club member instead of $37,500 at 5%, so you keep $30,000 more.",
"seller-disclosures-explained":
 "In the 1% Club, your home, pest and roof reports are on file before listing, paid by you and not part of the 1%, so the disclosures and reports tell the same story. On a $750,000 example sale, the fee is $7,500 instead of $37,500 at 5%.",
"selling-a-home-in-a-trust":
 "A trustee has a duty to the beneficiaries, and the fee comes out of their shares. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more to distribute.",
"selling-a-home-with-solar":
 "A solar lease buyout or loan payoff comes out of your proceeds, which makes the fee matter more. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more left after the payoff.",
"selling-an-inherited-home":
 "When several heirs share the proceeds, every dollar of fee comes out of their shares. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the heirs.",
"selling-as-is":
 "An as-is sale often means a lower price, which makes the fee even more important. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for you.",
"selling-in-an-hoa":
 "HOA document and transfer fees are small next to the commission. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so you keep $30,000 more after the HOA charges.",
"selling-more-than-one-property":
 "This guide is the 1% across several sales: 4% of each sale price stays with you against a 5% example. On four $750,000 sales, that is $120,000 more.",
"selling-with-tenants":
 "Investors watch net returns closely, and so should sellers of a rental. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more, whether you keep it or exchange into another property.",
"selling-with-unpermitted-work":
 "Unpermitted work can lower the price or cost money to fix. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%. The $30,000 you keep can cover a permit after the fact, or offset a lower price.",
"social-security-raise-and-medicare-2027":
 "A home sale gain can raise your Medicare premium two years later. The commission reduces that gain slightly, but it reduces your cash far more: on a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission.",
"specialist-inspections":
 "In the 1% Club, the seller's home, pest and roof reports are on file before listing, paid by the seller and not part of the 1%. On a $750,000 example sale, the fee is $7,500 instead of $37,500 at 5%, so the $30,000 kept covers any specialist report many times over.",
"supplemental-property-tax-bills":
 "The supplemental bill is the buyer's. For the seller, prorations stop at closing and the fee comes from proceeds: on a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so the seller keeps $30,000 more.",
"take-your-property-tax-base-with-you":
 "Proposition 19 can keep your property tax low on the next home; the 1% keeps more of your sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more toward the replacement home.",
"tax-when-you-sell-a-long-held-home":
 "The commission is a selling expense that lowers your taxable gain, but a lower fee still leaves you with more cash. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more in proceeds, even after a slightly larger taxable gain.",
"the-1031-exchange":
 "The commission is an exchange expense paid from the proceeds. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, which leaves $30,000 more equity with your intermediary for the replacement property.",
"the-california-fair-plan":
 "Insurance in wildfire areas costs more each year; the fee is a one-time cost when you sell. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for you.",
"the-final-walkthrough":
 "The walkthrough is one of the last steps before closing. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so the seller's proceeds are $30,000 larger at closing.",
"the-home-loan-process-step-by-step":
 "Many buyers are also sellers. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more toward your down payment, closing costs or reserves.",
"the-lenders-appraisal":
 "If an appraisal comes in low, cash is what covers the gap. If you are selling to buy, the 1% Club fee on a $750,000 example sale is $7,500 instead of $37,500 at 5%: $30,000 more to cover a gap without losing the home you want.",
"the-one-percent-saves-every-time-you-sell":
 "This guide is the 1% over a lifetime: the savings repeat on every sale. On each $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so two sales keep $60,000 more and four keep $120,000 more.",
"title-insurance-explained":
 "A seller's title and escrow charges are set by the companies and the county. The commission is the cost you choose: on a $750,000 example sale, $7,500 as a 1% Club member instead of $37,500 at 5%.",
"trading-two-stories-for-one":
 "Selling the two-story home funds the single-story one. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the new home, its upgrades or your savings.",
"va-loans-explained":
 "VA buyers can ask sellers for credits up to the 4% cap. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so a seller keeps $30,000 more and has room to offer a credit if it wins the right buyer.",
"vet-contractors-and-inspectors":
 "Good contractors and inspectors cost money; the fee does not have to cost as much. On a $750,000 example sale, a 1% Club member keeps $30,000 more than at a 5% total commission, enough to hire well for the work a home needs.",
"water-heaters-tank-or-tankless":
 "A new water heater is a small repair next to the listing fee. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so the $30,000 you keep covers a replacement many times over.",
"what-a-2-1-buydown-is":
 "Part of the 1% savings can pay for a buyer's rate buydown. On a $750,000 example sale, a seller who offers a $14,100 buydown credit is still about $15,900 ahead of a 5% listing.",
"what-a-long-time-owner-can-keep":
 "For a long-time owner, the commission is one of the biggest savings available at a sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more, alongside the tax savings this guide covers.",
"what-an-underwriter-looks-for":
 "Proceeds from selling your current home are an asset the underwriter can count once the sale closes. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for your down payment and reserves.",
"what-does-one-percent-get-you":
 "This guide is what the 1% buys: full service for 1% of the sale price. On a $750,000 example sale, that is $7,500 instead of $37,500 at 5%, so you keep $30,000 more.",
"what-owning-property-taught-me-about-selling":
 "The 1% Club grew out of these lessons: full service for one fee of 1% of the sale price. On a $750,000 example sale, that is $7,500 instead of $37,500 at 5%, so you keep $30,000 more.",
"your-net-at-closing":
 "Your net at closing is where the 1% shows up. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so your net is $30,000 higher, line for line.",
"what-the-one-percent-saves-at-sacramento-area-prices":
 'At the October 2026 Sacramento County median of $535,000, the 1% Club fee is $5,350 instead of $26,750 at 5%, so $21,400 more stays with the seller. On a $750,000 example sale, the difference is $30,000.',
"property-tax-due-dates-and-penalties":
 'When you sell, escrow pays any unpaid installment from your proceeds, and the 1% leaves more of those proceeds with you. On a $750,000 example sale, the fee is $7,500 instead of $37,500 at 5%, enough to cover several years of property taxes on the next home.',
"2027-loan-limits-sacramento":
 "Loan limits shape how many buyers can reach your price. On a $750,000 example sale, the 1% leaves $30,000 more with the seller, and part of it can go toward a buyer's rate buydown or closing credit, with the buyer's lender's approval.",
"sewer-lines-and-sewer-scope-inspections":
 'A sewer repair found during escrow is easier to handle when the listing fee is not taking 5%. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500, leaving $30,000 that can cover a repair and still leave money in your pocket.',
"smoke-and-carbon-monoxide-alarms-when-you-sell":
 'Alarms cost little; the listing fee costs a lot. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"medicare-advantage-open-enrollment-january-to-march":
 "Selling and moving can change your Medicare plan's service area, and the move's costs add up. On a $750,000 example sale, the 1% leaves $30,000 more with the seller than a 5% commission, money that can cover a move and a year of health costs.",
"selling-a-home-in-elk-grove":
 'On a $750,000 example sale in Elk Grove, the 1% Club fee is $7,500 instead of $37,500 at 5%, and the county transfer tax is $825 with no city tax added. That leaves $30,000 more with the seller on the fee alone.',
"rate-buydown-from-the-one-percent-savings":
 'At the $535,000 Sacramento County median, the 1% leaves $21,400 more with the seller than a 5% commission. A 2-1 buydown for the buyer costs about $10,071 of that, and the seller still keeps about $11,329.',
"selling-in-winter":
 'Whenever you list, the fee is the same: 1% of the sale price. On a $750,000 example sale, that is $7,500 instead of $37,500 at 5%, so $30,000 more stays with you in December or in April.',
"credit-scores-and-mortgage-pricing":
 "Buyers pay for lower scores through rate and points; sellers can help with a credit from what the 1% saves. On a $750,000 example sale, the 1% leaves $30,000 more with the seller than a 5% commission, and any credit needs the buyer's lender's approval.",
"winter-storms-gutters-drainage-and-grading":
 'Drainage fixes are some of the cheapest repairs before a sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, leaving $30,000 that easily covers gutters and grading with plenty to spare.',
"closing-in-december-or-january":
 'Whatever the tax year, a lower fee means a larger net. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more of your proceeds stays with you.',
"free-tax-help-for-older-adults":
 'Saving on tax preparation and saving on the sale of your home add up. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at a 5% commission: $30,000 more for you.',
"selling-a-home-in-the-city-of-sacramento":
 'Inside Sacramento city limits, transfer taxes on a $750,000 example sale are $2,887.50. The 1% Club fee on the same sale is $7,500 instead of $37,500 at 5%, so the seller keeps $30,000 more.',
"downsizing-math-two-sales":
 'Downsizing often means two sales in a few years, and the 1% applies to each. A $750,000 example sale and a later $535,000 sale leave $51,400 more with the seller than at 5%.',
"pre-listing-inspections":
 'A pre-listing inspection costs a few hundred dollars; the listing fee costs far more. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"buying-a-new-home-from-a-builder":
 'Buyers moving into a new home often sell one first. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller. That is money for upgrades, a rate buydown or reserves.',
"electrical-panels-fpe-zinsco-and-upgrades":
 'A panel replacement found in escrow is easier to absorb with a lower fee. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"seller-disclosure-packet-checklist":
 'A complete disclosure package protects the sale; a lower fee protects your net. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"long-term-care-costs-in-california":
 "When a home sale funds care, every dollar of fees comes out of the care budget. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller. That is about four months of assisted living at California's 2025 average.",
"selling-a-home-in-roseville":
 'At the $680,000 Placer County median, the 1% Club fee is $6,800 instead of $34,000 at 5%: $27,200 more for a Roseville seller. On a $750,000 example sale, it is $30,000.',
"the-client-dashboard-step-by-step":
 'Full service at 1%, with your whole file in view. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"how-long-a-home-sale-takes":
 'However long the sale takes, the fee does not grow with it. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"bridge-loans-and-helocs-buy-before-you-sell":
 'Buying first means repaying a bridge or line from the sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller. That is more to pay it off with.',
"old-plumbing-polybutylene-and-galvanized":
 'Repiping before a sale is easier with a lower fee. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"new-california-housing-laws-for-2027":
 'Whether a buyer sees ADU potential in your lot or not, the fee is the same 1%. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"downsizing-your-belongings":
 'Clearing a long-time home costs time and money; the listing fee should not add to it. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"selling-a-home-in-folsom":
 'On a $750,000 example sale in Folsom, the 1% Club fee is $7,500 instead of $37,500 at 5%, and the county transfer tax is $825. The seller keeps $30,000 more on the fee alone.',
"inherited-homes-and-the-one-percent":
 'In an estate sale, the fee comes straight out of what heirs share. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller. Split three ways, that is $10,000 more for each heir.',
"selling-a-vacant-home":
 'A vacant home costs money every month it sits; the fee should not add to it. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"debt-to-income-ratios-explained":
 "A seller credit toward a buyer's rate can lower the buyer's ratio, with the buyer's lender's approval. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller. Part of that can fund the credit.",
"window-and-door-replacement":
 'New windows are a visible upgrade; a lower fee leaves room to pay for them. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"form-1099-s-explained":
 'Your 1099-S shows the gross price; your net depends on costs. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"california-lifeline-phone-and-internet-discounts":
 'Small monthly savings add up; so do large one-time ones. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"selling-a-home-in-citrus-heights":
 'At the $535,000 Sacramento County median, the 1% Club fee is $5,350 instead of $26,750 at 5%: $21,400 more for a Citrus Heights seller.',
"the-one-percent-and-the-home-sale-exclusion":
 'A lower fee raises your cash by the full difference and your taxable gain by at most that much. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller. Even if all of it were taxable, you keep most of it.',
"showings-and-open-houses-safety":
 'Full service at 1% includes managing showings. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"buying-a-condo-hoa-and-fha":
 'Many condo buyers are selling a house first. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller. That can go toward the down payment or reserves.',
"sidewalks-driveways-and-trip-hazards":
 'Small concrete repairs before listing cost far less than the fee difference. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"selling-a-home-with-a-reverse-mortgage":
 'Every dollar above the reverse mortgage balance belongs to the owner or heirs. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"mature-driver-car-insurance-discount":
 'A course saves a little every year; the 1% saves a lot on each sale. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"selling-a-home-in-rancho-cordova":
 'On a $750,000 example sale in Rancho Cordova, the 1% Club fee is $7,500 instead of $37,500 at 5%, with $825 in county transfer tax and no city tax.',
"one-percent-flat-fee-and-discount-models":
 'Compare total cost against what is included. The 1% Club is full service for 1% total: on a $750,000 example sale, $7,500 instead of $37,500 at 5%.',
"multiple-offers-how-sellers-choose":
 'More offers mean a stronger price; a lower fee means more of it stays with you. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"hecm-for-purchase":
 'A HECM for Purchase needs a large cash down payment, often from the sale of the current home. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"pools-and-spas-safety-when-you-sell":
 'Adding a missing safety feature costs little next to the fee difference. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"transfer-disclosure-statement-line-by-line":
 'Careful disclosure protects the sale; a lower fee protects your net. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"free-home-repair-help-sacramento":
 'If you eventually sell, the fee matters as much as the repairs. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"selling-a-home-in-rocklin-and-lincoln":
 'At the $680,000 Placer County median, the 1% Club fee is $6,800 instead of $34,000 at 5%: $27,200 more for a Rocklin or Lincoln seller.',
"selling-a-second-home-with-the-one-percent":
 'With no home sale exclusion on a second home, every cost affects your after-tax result. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"short-sales-and-selling-with-little-equity":
 'When equity is thin, the fee can decide whether a sale needs lender approval. On a $750,000 example sale, 1% costs $30,000 less than 5%.',
"cash-or-mortgage-after-62":
 'More proceeds give you more choices between cash and a loan. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"attic-insulation-and-ventilation":
 'An attic upgrade costs a fraction of the fee difference. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"easements-and-encroachments":
 'Title questions are part of full service at 1%. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"aging-in-place-home-modifications":
 'If a move beats a major remodel, the 1% keeps more for the next home. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"selling-a-home-in-west-sacramento-and-davis":
 'At the $624,000 Yolo County median, the 1% Club fee is $6,240 instead of $31,200 at 5%: $24,960 more for the seller.',
"selling-a-home-after-a-spouse-dies":
 'Whatever the timing, the fee comes out of what the surviving spouse keeps. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the survivor.',
"selling-a-home-during-a-divorce":
 'In a divorce, both spouses pay the fee out of the same proceeds. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more to divide, or $15,000 more for each spouse in an equal split.',
"selling-a-parents-home-power-of-attorney-or-conservatorship":
 'The proceeds of a parent\'s home often pay for their care. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the parent.',
"selling-a-manufactured-or-mobile-home":
 'The 1% is one hundredth of the price at any price. On a $200,000 example sale, that is $2,000 instead of $10,000 at 5%; on a $750,000 example sale, $7,500 instead of $37,500.',
"selling-a-home-with-a-septic-system-or-well":
 'A septic pumping, an inspection and a water test cost far less than the fee difference. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the seller.',
"defensible-space-and-fire-disclosures-when-you-sell":
 'Brush clearing, vent screens and gutter covers cost a fraction of the fee difference. On a $750,000 example sale, the 1% Club fee is $7,500 instead of $37,500 at 5%: $30,000 more for the seller.',
"selling-a-home-in-carmichael-fair-oaks-and-orangevale":
 'On a $750,000 example sale in Carmichael, Fair Oaks or Orangevale, the 1% Club fee is $7,500 instead of $37,500 at 5%, so $30,000 more stays with the seller.',
"selling-a-home-in-el-dorado-hills-and-cameron-park":
 'At the $699,500 El Dorado County median (C.A.R., October 2026), the 1% Club fee is $6,995 instead of $34,975 at 5%: $27,980 more for the seller.',
}
