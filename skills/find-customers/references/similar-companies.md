# Similar companies nearby (`drs-similar`)

The user names one company, for example `"XYZ Pvt Ltd" Pune`. Find active businesses like it, near it, who could buy from the user's business.

## Inputs

- **Example company**: a name, with or without its legal ending, and ideally a city. A website or registry number works too.
- **The user's business**: the website and customer profile from earlier in the chat. If there are none, ask for the website first and run Steps 1–2 briefly; prospects only make sense against what the user sells.
- `as:` the role of the example company:
  - `as:customers` (default): it is a typical customer of the user; find more like it.
  - `as:competitors`: it competes with the user; list its nearby competitors for research, and skip outreach.
- `near:` how far to search: `near:25km` (default), any number such as `near:50km`, or `near:city` to stay inside the city.
- All the usual options still apply: `n:`, `must:`, `get:`, `ind:`, `lang:`.

## 1. Identify the example company

1. Search the name with and without its legal ending. Endings to recognise: Pvt Ltd, Private Limited, Ltd, Limited, LLP, OPC, Inc, LLC, Corp, Co, GmbH, AG, SA, SAS, SARL, BV, NV, SRL, Pty Ltd, PLC, KK, Sdn Bhd, Pte Ltd, and the local-language forms.
2. Find its website, address, what it makes or sells, its customers and its rough size (staff, plant size, turnover band if published).
3. Check the business registry where one is public. The legal ending tells you which: in India, Pvt Ltd, Ltd and OPC are companies, and LLP is a limited liability partnership; elsewhere, the country's company register. Record the industry code (for example, NIC in India, SIC in the UK, NACE in the EU, NAICS in the US) and the registered address with its postcode or PIN code.
4. **If several companies match**, show up to 5 with city and what each does, and ask which one. Never guess.
5. If the registry shows it struck off or dissolved, say so; still use it as an example if the user wants.

## 2. Describe "similar", then confirm

Write the profile in one line and show it before searching, for example:

> Similar to XYZ Pvt Ltd: CNC-machined auto parts, sells to car makers, 50–200 staff, Pvt Ltd, Chakan MIDC (Pune), industry code 29301.

Match on, in this order of weight: main products or services, customer type, industry code, size band, legal form. Legal form is a weak signal: use it only to break ties.

If the user doesn't answer, carry on with this profile.

## 3. Search nearby

Work outwards, and stop widening once you have about 3 times the number of leads wanted:
1. **The same industrial area or estate** (for example, the same MIDC area, SIDCO estate, GIDC estate, industrial park or business park).
2. **The same city.**
3. **Surrounding areas** within the `near:` distance: neighbouring towns, estates and districts.

Sources, used in the country's language too:
- Maps: `<product or industry> near <area>`, `<industry> in <industrial estate>`.
- Registry searches by industry code plus postcode or locality (public registry viewers often list companies by both).
- Members of the local industry association, the estate's own association, and the chamber of commerce.
- Exhibitor lists from trade fairs for that industry, filtered by city.
- Directory categories for that product and city.
- `"competitors of <example company>"`, `"<product> manufacturers in <area>"`, and the example company's own "clients" or "partners" pages, which often name similar firms.
- Suppliers' and buyers' "our customers" pages that list the example company: the other names on the same list are often alike.

Record each candidate's distance from the example company: in km where both addresses are known, otherwise "same estate", "same city" or "nearby town".

## 4. Then the usual steps

Run Steps 4–6 of the skill on the candidates: the lead history check, the activity check, the chosen contact details and scoring. **Always leave out the example company itself**, and any company in the same group (same website domain or parent company).

Scoring: use the normal score, but "fit" (up to 4) means **how closely it matches the profile from section 2**. Add two columns after `reason`:
- `similar_because`: the matching points, for example "same product: CNC parts; same MIDC; similar size".
- `distance`: from section 3.

With `as:customers`, write outreach (Step 7) as usual; the example company can't be named in messages unless the user says it is a customer and agrees. With `as:competitors`, skip outreach and say so.

## 5. Summary

Open the run summary with the example company as identified (name, city, what it does, registry status), the one-line profile, and how far the search went (estate, city or radius). Then give the usual summary.
