# Indonesian (Bahasa Indonesia) typography rules

Shared rules for any DESIGN.md in this repo that ships Indonesian UI. A brand file can override a value, but it should say so. The same conventions largely apply to Malay (Bahasa Melayu).

## Language tag

- Set `lang="id"` (or `lang="ms"` for Malay).

## Fonts

- Indonesian uses the basic Latin alphabet with no special characters, so any Latin UI font works.

## Length

- Indonesian strings are often noticeably longer than English (`Lihat semua promo` for "See all promos"). Test buttons, tabs and chips with real copy and let labels wrap or truncate gracefully.

## Numbers, money, dates

- Thousand separator is a dot, decimal separator a comma: `1.084.000`.
- Money: `Rp1.084.000` or `Rp 1.084.000`. Apps often abbreviate large amounts: `Rp15rb` (ribu, thousand), `Rp1,2jt` (juta, million).
- Dates: `16 Des 2026` or `16/12/2026` (day first). Time: `15.30` or `15:30`.

## Copy tone

- Consumer apps commonly address users as `kamu` (friendly) rather than `Anda` (formal). Pick one and keep it.
- Buttons are short imperatives: `Pesan`, `Lanjut`, `Bayar sekarang`.
