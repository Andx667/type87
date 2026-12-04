# Type 87 RCV

The Type 87 reconnaissance and patrol vehicle is the JGSDF's wheeled scout car, built by Komatsu from 1987. In Eden and Zeus it is under **BLUFOR > JGSDF > APCs** as **Type 87 RCV** (classname `t87_type87_b`).

A fictional modernized version, **Type 87 RCV Kai** (classname `t87_type87_kai_b`), is listed next to it. It is the same vehicle and weapons with Arma's 2035 electronics; see [Real version and Kai](#real-version-and-kai).

## Crew

| Seat | Where | What they do |
| --- | --- | --- |
| Driver | hull front right | drives; always turned in, looks through his three hatch periscopes |
| Gunner | turret left | 25 mm cannon and coaxial machine gun; can turn out |
| Commander | turret right | commander's sight and smoke launchers; can turn out |
| Rear observer | hull rear left | watches the rear through a fixed periscope just behind the turret |
| Front observer | hull front left | watches ahead through his hatch periscope |

The driver and both observers stay turned in and sit inside the hull, near its centreline. Turned out, the gunner and commander use their own weapons and binoculars. They can't fire the vehicle's weapons while turned out.

## Weapons

| Weapon | Ammunition |
| --- | --- |
| 25 mm Oerlikon KBA autocannon | 300 HEI-T (2 belts of 150) and 100 APDS-T (2 belts of 50); switch belts like on the Gorgon's cannon |
| 7.62 mm coaxial machine gun | 4,000 rounds (2 belts of 2,000) |
| Smoke launchers (commander) | 2 salvos of 6 grenades |

The cannon fires at the real KBA's 600 rounds per minute. Elevation is -10° to +45°.

The cargo holds an MAAWS recoilless rifle with 4 HEAT and 2 HE rounds, standing in for the Carl Gustaf the real crew carries.

## Real version and Kai

The **Type 87 RCV** has the real vehicle's 1987 equipment. The **Type 87 RCV Kai** keeps the vehicle and its weapons and adds Arma's 2035 electronics.

| | Type 87 RCV | Type 87 RCV Kai |
| --- | --- | --- |
| Gunner's sight | day and night vision (image intensifier), 3x and 8x | day, night vision, thermal, three zoom levels |
| Gunner's reticle | aim chevron with lead marks (every 10 mils at 3x, every 5 mils at 8x; long marks every second) | Gorgon reticle |
| Ranging | by hand: set the sight range with Page Up/Down | laser rangefinder, automatic ranging |
| Lead on moving targets | aim off by eye | computed by the fire control |
| Gun stabilisation | none: the sight moves with the hull | stabilised |
| Commander's sight | day only, 5x and 12x with the gunner's reticle (marks every 5 mils at 5x, every 2 mils at 12x), laser rangefinder, not stabilised | day, night vision, thermal, stabilised |
| Driver | periscopes, night vision, no compass | periscopes, night vision, thermal, compass and heading, rear view camera |
| Observers | periscopes, day only | periscopes with night vision |
| Missile warning | none | yes |
| GPS and screen panels (minimap, sensors, crew feeds) | none | yes |
| Sensors | none | thermal (3 km) and day (2 km) channel of the gunner's sight, 60° wide, looking where the gun points |
| Datalink | none | shares the targets it sees, receives other datalink units' targets, reports its position |

Both show the crew readout with speed and damage. In the Type 87 RCV's sights only the turret position, the gunner's set sight range and the commander's laser range (Lase range key) are shown; the commander reads the range and the gunner sets it with Page Up/Down; the Kai's show the Gorgon's digital readouts (heading, laser range, target speed). Switch between the real gunner's 3x and 8x with the optics mode key; the reticle's lead marks are only right at the power they are drawn for, and each power has its own.

In the Kai, the gunner's and commander's right screen panel opens on the sensor screen (zoom 4, 2, 1 and 8 km); every crew seat can switch either panel to it.

The Kai's driver has a rear view camera, shown as a small picture at the bottom of the screen. Open and close it from the scroll menu (**Open rear camera** / **Close rear camera**). It also opens by itself when you reverse and closes again when you drive forward; if you opened it yourself, it stays open until you close it. It needs picture-in-picture turned on in the video options, otherwise the picture stays black.

## Paint schemes

Both versions come in five paint schemes. Pick one in the Virtual Garage or in Eden under **Edit vehicle appearance**, or in a script with `[_vehicle, ["<scheme>", 1]] call BIS_fnc_initVehicle` (run it where the vehicle is local; Eden and Zeus do that for you).

| Scheme | Name | |
|---|---|---|
| JGSDF | `t87_jgsdf` | the JGSDF two-tone camouflage with the flags and Japanese lettering (default) |
| JGSDF, no markings | `t87_jgsdf_plain` | the same without the flags and lettering |
| US woodland | `t87_woodland` | four-colour woodland after the US MERDC scheme: green, field drab, sand and black |
| Green | `t87_green` | plain green |
| Desert | `t87_desert` | plain sand |

All schemes keep the dirt and wear of the original paint.

## External gear

Gear on the outside of the vehicle can be hidden piece by piece: in the Virtual Garage and in Eden under **Edit vehicle appearance**, or in a script with `_vehicle animateSource [<source>, 1, true]` (0 shows it again).

| Garage entry | Source | What it hides |
|---|---|---|
| Hide upper jerry can | `t87_hide_jerrycan_1` | the upper jerry can on the rear plate |
| Hide lower jerry can | `t87_hide_jerrycan_2` | the lower jerry can on the rear plate |
| Hide shovel | `t87_hide_shovel` | the shovel on the left side, above the rear wheels |
| Hide axe | `t87_hide_axe` | the axe below the shovel |
| Hide pick | `t87_hide_pick` | the pick head at the left rear corner |
| Hide long bars | `t87_hide_bars` | the two long bars on the left side, in front of the door |
| Hide antennas | `t87_hide_antennas` | the two whip antennas behind the turret (their mounts stay) |
| Hide mirrors | `t87_hide_mirrors` | both mirrors with their arms |
| Hide headlight guards | `t87_hide_guards` | the wire guards in front of the headlights |

With ACE, players can take the jerry cans and the shovel off with the ACE interaction menu at the item (**Take jerry can**, **Take shovel**): the shovel goes into the inventory as an entrenching tool, each jerry can is put on the ground next to the player (with ACE refuel they hold fuel and can be carried and used to refuel). There is no action to put them back.

With ACE, the Kai has hunter-killer: the commander can watch through the gunner's sight and slew the main turret onto the target in their own sight, and the gunner can watch through the commander's sight (ACE keybinds). The real version has no such link. When the vehicle burns out, the flames come out of the turret hatches.

With [MTS Enhanced](https://github.com/Metis-Team/mts_enhanced) (its map component, which needs ACE), players standing outside the vehicle can put their map on the left side door or the front glacis with the ACE interaction menu (**Place map**). Anyone can then open it or pick it up. Mods with their own Type 87 variants can add the action to their classes with `mts_map_fnc_placeMapOnVehicle` and the values in `addons/compat_mts/XEH_postInit.sqf`.

With [ACRE2](https://github.com/IDI-Systems/acre2) (and ACE), the crew talk on a crew intercom, the commander as master. There are two vehicle radios, both PRC-117F, which every crew seat can use: driver, gunner, commander and both observers. Infantry outside can talk to the crew through the infantry phone at the rear left.

## Mobility

| | |
| --- | --- |
| Weight | 15 t |
| Engine | 305 PS diesel |
| Gearbox | 6 forward gears, automatic in game |
| Top speed | 100 km/h |
| Drive | 6x6, front four wheels steer |
| Amphibious | no |

The values come from the real vehicle, see [The real vehicle](research.md).

## Armour and damage

The Type 87 is damaged like the vanilla Gorgon: rounds have to get through its armour plates, and what's behind them takes the damage.

| Part | Protection |
| --- | --- |
| Hull front, turret front | 30 mm steel: stops 7.62 mm, not 12.7 mm |
| Hull sides and rear, turret sides | 20 mm steel: stops 7.62 mm except at close range |
| Roof and floor | 10 mm steel |

Hits are less effective at a slant, as the plates get thicker along the path of the round. Damage boxes on the crew readout:

| Part | Effect when destroyed |
| --- | --- |
| Hull | the vehicle is destroyed |
| Engine (rear right) | the vehicle can't drive |
| Fuel tank (rear left) | fuel runs out, may burn |
| Wheels | the vehicle drives badly or not at all |
| Turret, gun | the turret can't turn, the gun can't fire |

The real armour thickness is not published; the values above are chosen for gameplay, see [The real vehicle](research.md). The vehicle is a little less tough overall than the Gorgon and about as tough as the Marid.

## Not done yet

- No interior: turned in, the crew look through their sights only.
- The model and textures are high detail, so the game stutters noticeably the first time a Type 87 spawns or comes into view while it loads them. It goes away after that.
- The editor picture and map icon are still the Gorgon's.
