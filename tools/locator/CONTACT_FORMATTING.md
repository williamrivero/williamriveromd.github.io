# Locator contact display formatting

Checked December 4, 2026. Formatting applies at rendering time across all service filters, including linked-service cards, copied contact details, and the NHFR laboratory list. Source addresses and phone fields are retained; no new address, coordinate, or contact is inferred from Maps.

Addresses use proper capitalization, retaining postal codes, unit identifiers, initials, Roman numerals, recognized acronyms, and deliberate internal capitals. Formatting does not expand an abbreviated street or change a location.

Phone display uses `+63` followed by the national destination code and subscriber number. The domestic trunk `0` is omitted after `+63`. Examples: `+63 2 8123 4567`, `+63 32 234 5678`, `+63 917 123 4567`. Mobile network prefixes are not geographic area codes. Extensions are shown separately and never appended to the dialed base number. Combined fields are split and duplicate number-and-extension entries are deduplicated; different published extensions are retained.

An explicit published area code wins over facility geography. The existing sourced city/province table supplies a missing area code only when the location is unambiguous and the subscriber length is compatible. Seven-digit numbers in area code 02, missing-code numbers with ambiguous geography, and unresolved numeric contacts remain visible for confirmation without a guessed Call link. Non-numeric contact text is not treated as a phone number. Numbering conformity does not verify ownership, reachability, or a current subscription.

References:

- NTC Fundamental Numbering Plan, MC 11-5-94A and allocation table, official Supreme Court archive: https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/39837
- NTC MO 10-10-2017, eight-digit subscriber numbers within area code 02: https://region7.ntc.gov.ph/wp-content/uploads/2024/01/MO-10-10-2017.pdf
- NTC MC 4-6-98, area code 2 geographic coverage: https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/42486
- NTC MC 02-12-2020, assignment of service prefix 89X to cellular mobile service; official UP Law Center regulatory register, page 5: https://naro.law.upd.edu.ph/wp-content/uploads/2022/11/10-49.pdf
- ITU national numbering-plan index, Philippines country code +63: https://www.itu.int/oth/t0202

Checks: `test_phone_normalize.cjs` (JS/Python parity and area-code table), `test_round7_card_content.cjs` (actual contact-card rendering, address case, split numbers and safe unresolved contacts), and `test_center_details.cjs` (details actions and state preservation).
