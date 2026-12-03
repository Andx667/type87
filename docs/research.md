# Type 87 RCV: real-life values

Research for the "real" version and as the base for the "modernized" one. Status: first pass, 2026-12-03.

## Sources

| Key | Source | Notes |
| --- | --- | --- |
| MOD | [JGSDF 2nd Division equipment page](https://www.mod.go.jp/gsdf/nae/2d/kuniwomamoru/soubihin/sourin/87sikiteisatukeikaisya.htm) | Official. Only seen through a search summary (the page refuses automated access). |
| JAW | [Japanese Wikipedia](https://ja.wikipedia.org/wiki/87%E5%BC%8F%E5%81%B5%E5%AF%9F%E8%AD%A6%E6%88%92%E8%BB%8A) | Most detailed; cites 矢作 2019 and PANZER 2012–2013. |
| ENW | [English Wikipedia](https://en.wikipedia.org/wiki/Type_87_RCV) | |
| AT | [army-technology.com](https://www.army-technology.com/projects/type-87-reconnaissance-and-patrol-vehicle/) | 2011. Detailed on hatches and optics, but differs on ammunition counts. |
| TAFV | [tank-afv.com](https://tank-afv.com/coldwar/Japan/type-87-wheeled-afv.php) | Mostly repeats AT; some odd values (8 mm armour, 7.92 mm MG, 10–15 t). Low weight. |
| RHM | [Rheinmetall KBA brochure](https://www.rheinmetall.com/Rheinmetall%20Group/brochure-download/Weapon-Ammmunition/D867e0125-Oerlikon-automatic-cannon-KBA-25x137.pdf) | Gun manufacturer. |
| NW | [NavWeaps KBA](https://navweaps.com/Weapons/WNIT_25mm-80_KBA.php) | Muzzle velocities per round. |
| T82 | [Type 82 (ENW)](https://en.wikipedia.org/wiki/Type_82_Command_and_Communication_Vehicle) | Shares the lower hull and automotive parts. |
| NIC | [Niconico Pedia](https://dic.nicovideo.jp/a/87%E5%BC%8F%E5%81%B5%E5%AF%9F%E8%AD%A6%E6%88%92%E8%BB%8A), [Pixiv Encyclopedia](https://dic.pixiv.net/a/87%E5%BC%8F%E5%81%B5%E5%AF%9F%E8%AD%A6%E6%88%92%E8%BB%8A) | Fan encyclopedias, not primary. Only sources found on stabilisation. |

Game wikis (War Thunder, Wargame) were found but not used as sources.

## Values

### General

| Item | Real value | Sources | Our build | Note |
| --- | --- | --- | --- | --- |
| Crew | 5 | MOD, JAW, ENW, AT | 3 seats + 2 cargo | Matches in count. |
| Combat weight | about 15 t | MOD, JAW, ENW, AT | 15 t (Geometry LOD) | OK. |
| Length | 5.99 m (hull 5.525 m) | MOD, JAW, ENW; AT says 5.9 m | model about 5.8 m incl. gun | Model a few % short; width matches exactly, so left unscaled. |
| Width | 2.48 m | all | hull 2.48 m | OK. |
| Height | 2.80 m | all | about 2.75 m to hatch tops | OK. |
| Ground clearance | 0.45 m | ENW, AT | about 0.47 m | OK. |
| Manufacturer | Komatsu (vehicle), Japan Steel Works (licence-built gun) | JAW, ENW, AT | – | |
| In service | 1987 (adopted), 111 built 1987–2013 | JAW, ENW | – | AT: "about 100". |
| Successor | Type 25 reconnaissance and patrol vehicle (25式偵察警戒車) | JAW | – | |

### Crew positions and hatches

| Seat | Position | Hatch / vision | Sources |
| --- | --- | --- | --- |
| Driver | hull front **right** | one-piece hatch opening right; integral periscope + 3 fixed; passive night driving device can replace a day periscope | JAW, ENW, AT |
| Front observer / radio operator | hull front left | own hatch, one forward periscope | JAW, ENW, AT |
| Commander | turret right | circular hatch; roof-mounted sight + 6 periscopes | JAW, ENW, AT |
| Gunner | turret left | circular hatch opening rearwards; day/night sight + 1 periscope | JAW, ENW, AT |
| Rear observer | hull rear left, facing rear | hatch on the right side (JAW); one rearward periscope (AT) | JAW, AT |

Doors: left side between axles 2 and 3; right side between axles 1 and 2, opening forwards (ENW, AT).

**Build mismatch:** our driver view and driver get-in point are on the left. They belong on the right; the left front hatch is the front observer's.

### Mobility

| Item | Real value | Sources | Our build |
| --- | --- | --- | --- |
| Engine | Isuzu 10PBI, V10 4-stroke liquid-cooled diesel, rear right | JAW, ENW, AT | – |
| Power | 305 PS at 2,700 rpm (about 224 kW) | MOD, JAW, ENW, AT | 225 kW, but `redRpm` 2,100 |
| Torque | not found | – | 1,230 Nm (estimate) |
| Transmission | manual, 6 forward + 1 reverse | JAW, AT | automatic, 5 forward |
| Drive | 6x6; normally the rear four wheels are driven | JAW | all six driven |
| Steering | front four wheels, power steering | JAW, ENW, AT | front four (30° / 18°) |
| Suspension | coil springs | ENW, AT | – |
| Tyres | run-flat combat tyres, central tyre inflation (AT, TAFV); no tyre size found | JAW, AT | – |
| Top speed | about 100 km/h | MOD, JAW, ENW, AT | 100 km/h |
| Range | 500 km | JAW, ENW, AT | – |
| Fuel capacity | not found | – | 24 (Arma units) |
| Gradient / side slope | 60 % / 30 % | TAFV | – |
| Vertical step / trench | 0.6 m / 1.5 m | AT, TAFV | – |
| Fording | 1 m without preparation | AT, TAFV | – |
| Amphibious | no | JAW, ENW | `canFloat = 0` |

### Protection

| Item | Real value | Sources |
| --- | --- | --- |
| Hull | rolled steel armour, fully welded | JAW, ENW, AT |
| Protection level | small arms and shell splinters | AT |
| Thickness | not found (TAFV's "8 mm" is unsupported) | – |
| NBC | none | JAW, ENW |
| Fire suppression | two automatic extinguishers (TAFV only) | TAFV |

### Armament

| Item | Real value | Sources | Our build |
| --- | --- | --- | --- |
| Main gun | 25 mm Oerlikon KBA (KBA-B02), 25x137 mm, 80 calibres, gas-operated, licence-built by Japan Steel Works | JAW, ENW, AT | vanilla 30 mm with 25 mm rounds |
| Feed | dual belt feed, instant switch between AP and HE | JAW, RHM | two muzzles (HE/AP) – matches |
| Rate of fire | up to 600 rds/min; rapid single shot up to 175 rds/min | RHM, AT | 600 rds/min |
| HEI-T muzzle velocity | 1,100 m/s | NW, Nammo | 1,100 m/s |
| APDS-T muzzle velocity | 1,335 m/s; penetrates 25 mm at 30° at 2,000 m | JAW, ENW, NW | 1,335 m/s |
| Other KBA rounds | SAPHEI-T, TP-T, TPDS-T, APFSDS-T | AT | – |
| Rounds carried | **400** (JAW, ENW) vs **140** (AT, TAFV) | – | 400 (2×150 HEI + 2×50 APDS) |
| Elevation | -10° to +45°, 360° traverse | JAW, ENW | -10° to +45° |
| Turret drive | **manual** (JAW) vs **powered** (ENW, AT) | – | powered (vanilla) |
| Coaxial MG | 7.62 mm Type 74, right of the gun | JAW, ENW, AT | `LMG_coax_ext`, right of the gun |
| Coax rounds | **4,000** (JAW, ENW) vs **400** (AT, TAFV) | – | 1,000 (5×200) |
| Smoke | per turret side: early 3x 60 mm Type 74, later 4x 76 mm | JAW; ENW/AT mention 3 or 4 per side | 6 grenades |
| Carried weapons | 84 mm recoilless rifle (Carl Gustaf) with ammunition | JAW | none |
| Optional | ground surveillance radar No. 2 and close-range night vision device on the turret roof | JAW | – |

### Optics and fire control

| Seat | Real | Sources | Our build |
| --- | --- | --- | --- |
| Gunner | day/night sight; night channel is low-light (image intensifier); aimed by hand, no automatic fire control | MOD, JAW, AT, [trafficnews](https://trafficnews.jp/post/80675/3) | day + NVG, 3x and 8x, sight range set by hand, no lead (Kai: Gorgon sight with thermal and fire control) |
| Commander | roof-mounted sight + 6 periscopes; no night sight mentioned | AT | day only, 5x/12x, laser rangefinder (Kai: thermal) |
| Driver | periscopes; low-light night driving device | MOD, JAW, AT | three-periscope view, NVG (Kai: also thermal) |
| Stabilisation | the prototype had a gun stabiliser, production vehicles don't; no anti-sway device | NIC | none (Kai: both axes) |
| Magnification, rangefinder | not found | – | – |
| Radios | not named; antennas on both turret sides | AT | – |

No source mentions a thermal sight or a laser rangefinder.

## What follows for the build

### Fix in both versions

1. Move the driver to the front right (driver view, get-in point, hatch selection), the front observer to the front left.
2. Engine: `redRpm` 2,700 and `maxOmega` about 283 rad/s, torque curve rescaled to that range.
3. Gearbox: 6 forward gears.
4. Get-in points by the real doors (left between axles 2–3, right between axles 1–2) and the driver hatch.
5. Rear observer as a cargo or FFV-less turret seat facing rear.
6. 84 mm recoilless rifle in the vehicle inventory (vanilla MAAWS as the stand-in).

### Real version

- Gunner sight: day + NVG, no thermal; no automatic zeroing on the 25 mm (manual ranging).
- Commander: day sight only.
- Driver: NVG.
- Smoke: 2x3 (early) or 2x4 (late) — pick one era.
- Rate of fire: 600 rds/min is real; the vanilla 30 mm uses 200. Gameplay call.
- Turret drive: sources disagree (manual vs powered); slower traverse is a plausible middle ground.

### Modernized version (fictional)

- Keeps thermal sights and automatic zeroing (current Gorgon setup), rear view camera, 2x4 smoke.

## Decisions (2026-12-03)

- Ammunition: 400 main-gun rounds, 4,000 coax rounds (JAW, ENW).
- Turret drive: powered, as in vanilla (a hand-cranked turret isn't practical in Arma).
- Gearbox: 6 forward gears, but automatic.
- Smoke: vanilla behaviour, two salvos of six grenades (matches the early 2x3 tubes).
- Applied: driver front right, engine at 2,700 rpm, 6 gears, rear observer seat, MAAWS in the inventory. Get-in points at the real doors are still open (TODO.md).

## Decisions: real version and Kai (2026-12-03)

- Two versions on one model: the real Type 87 (`t87_type87_b`) with 1987 technology, and the fictional Type 87 RCV Kai (`t87_type87_kai_b`) with Arma's 2035 electronics. The plan is in TODO.md.
- Kai: electronics only (sights, fire control, sensors, readouts), since the model is the same. No new weapons or ammunition.
- Stabilisation: none on the real version (production vehicles have no stabiliser, NIC; War Thunder's wiki and forum say the same, not used as sources). The Kai is stabilised in both axes.
- Rate of fire: the real 600 rds/min, on both versions.
- Rear view camera on the Kai: vanilla screen panels can only show a crew member's view or a missile camera, and the driver has no interior with a screen to render one to, so the camera is scripted and shown as a small picture on the driver's screen.
- Gunner sight magnification: not found, so 3x and 8x (two power steps like many sights of the period); the reticle is a generic aim chevron with lead ticks, not the Type 87's own.
- Commander: laser rangefinder kept for gameplay (no source has one), so the crew can range for the hand-set gunner sight; the gunner's reticle at 5x and 12x, a little more than the gunner for spotting (no source).
- Damage boxes (HULL, ENG, FUEL…) stay on the real version's crew readout for playability, although a 1987 crew wouldn't have them.
- Factions: JGSDF only for now; NATO with other camouflage later.
- Armour: thickness not found (one source says 8 mm, which is too thin for the welded steel hull against small arms and splinters it is described with). Chosen for gameplay: front 30 mm (stops 7.62 mm, not 12.7 mm), sides and rear 20 mm, roof and floor 10 mm, all as the material `armour`; damage model and hit points after the vanilla Gorgon, overall `armor` 300 (Gorgon 480, Marid 270). Engine rear right (sources); fuel tank position not found, assumed rear left.

## Open questions

- Armour thickness and protection level in numbers; fuel tank position.
- Engine torque, fuel capacity, tyre size, wheelbase, turning radius.
- Sight magnifications.

Possible sources for these: the JGSDF technical data / defence white papers, PANZER magazine 2012–2013, 矢作 2019 (cited by JAW), the [Japanese Type 82 article](https://ja.wikipedia.org/wiki/82%E5%BC%8F%E6%8C%87%E6%8F%AE%E9%80%9A%E4%BF%A1%E8%BB%8A) for shared chassis values.
