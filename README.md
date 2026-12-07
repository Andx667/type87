# Type 87 RCV

<p align="center">
    <img src="./img/banner.jpg" alt="Type 87 RCV">
</p>

<p align="center">
    <a href="https://github.com/Andx667/type87/issues">
        <img src="https://img.shields.io/github/issues-raw/Andx667/type87.svg?style=flat-square&label=Issues" alt="Type 87 RCV Issues">
    </a>
    <a href="https://github.com/Andx667/type87/blob/main/LICENSE">
        <img src="https://img.shields.io/badge/License-MIT%20%2F%20CC%20BY%204.0-blue?style=flat-square" alt="Type 87 RCV License">
    </a>
    <a href="https://steamcommunity.com/sharedfiles/filedetails/?id=3850501656">
        <img src="https://img.shields.io/steam/subscriptions/3850501656?style=flat-square&label=Workshop" alt="Type 87 RCV on the Steam Workshop">
    </a>
    <br>
    <img src="https://img.shields.io/github/actions/workflow/status/Andx667/type87/check.yml?style=flat-square&label=Check" alt="Check">
    <img src="https://img.shields.io/github/actions/workflow/status/Andx667/type87/validate.yml?style=flat-square&label=Validate" alt="Validate">
</p>

__Requires__ [CBA_A3](https://github.com/CBATeam/CBA_A3).

__Type 87 RCV__ (T87) adds the Japan Ground Self-Defense Force's Type 87 reconnaissance and patrol vehicle (87式偵察警戒車): a 6x6 armoured car with a 25 mm Oerlikon autocannon and a 7.62 mm coaxial machine gun. It comes as the real 1987 vehicle and as the __Type 87 RCV Kai__, a fictional modernized version with Arma's 2035 electronics.

The project is entirely __open-source__ and any contributions are welcome.

Vehicle guide (crew, weapons, both versions, paint schemes, gear, armour, mod support): [docs/type87.md](./docs/type87.md). 
Steam Workshop: <https://steamcommunity.com/sharedfiles/filedetails/?id=3850501656>. 
Discord: <https://discord.gg/ag4v6kxYAa>. 

## Features

- __Two versions__ for BLUFOR, faction JGSDF, in Eden and Zeus:
  - __Type 87 RCV__: the real vehicle's 1987 equipment. Day and image-intensifier sights with a hand-set sight range, lead by eye, no stabilisation, no thermal, no GPS
  - __Type 87 RCV Kai__: thermal sights, laser rangefinder and fire control, stabilisation, missile warning, sensors and datalink, GPS, a driver's compass and a rear view camera
- __Crew of five__ like the real vehicle: driver, gunner, commander, front observer and a rear observer looking rearwards. Gunner and commander turn out and use their own weapons
- __Weapons__: 25 mm Oerlikon KBA at its real 600 rounds per minute with HEI-T and APDS-T belts, 7.62 mm coaxial machine gun, smoke launchers, and an 84 mm recoilless rifle (MAAWS) in the cargo, as the real crew carries one
- __Five paint schemes__: JGSDF with and without markings, US woodland, green and desert
- __Hideable gear__: jerry cans, tools, antennas, mirrors and headlight guards, in the Virtual Garage and Eden
- __Armour like the Gorgon's__: plates that stop 7.62 mm from the front and sides; hull, engine, fuel tank, wheels, turret and gun are damaged separately
- __Driving values from the real vehicle__: 15 t, 305 PS, six forward gears, 100 km/h, not amphibious

### Optional mod support

Loaded automatically when the other mod is:

- [ACE3](https://github.com/acemod/ACE3): take the jerry cans and shovel off the vehicle, hunter-killer in the Kai, cook-off from the turret hatches
- [ACRE2](https://github.com/IDI-Systems/acre2): crew intercom, two PRC-117F radios for the whole crew, infantry phone at the rear
- [MTS Enhanced](https://github.com/Metis-Team/mts_enhanced): place your map on the side door or the front glacis

## Contributing

For new contributors, see the [Contributing Setup & Guidelines](./.github/CONTRIBUTING.md). Open work is in [TODO.md](./TODO.md), the real vehicle's values in [docs/research.md](./docs/research.md).

Repository layout:

- `addons/main/`: mod version and shared macros
- `addons/type87/`: vehicle config, `model.cfg`, P3D and textures (`data/`)
- `addons/compat_ace/`, `addons/compat_acre/`, `addons/compat_mts/`: optional support for ACE3, ACRE2 and MTS Enhanced, loaded only with those mods
- `type87_work.blend`: Blender source. Collection `Type87` holds the separated parts, collection `P3D` the LODs exported with Arma 3 Object Builder
- `source/textures/`: the download's textures, unchanged; `tools/convert_textures.py` turns them into Arma's `_co`, `_nohq`, `_smdi` and `_as`
- `source/camo/`: pattern noise baked into the hull textures' UV layout by `tools/camo/bake_noise.py`; `tools/camo/build_camo.py` removes the markings and builds the paint schemes from it
- `tools/armour/build_armour.py`: builds the Fire Geometry (armour plates, engine, fuel tank) and the Hit-points LOD in the Blender source
- `tools/promo/build_promo.py`: renders the promo images, the launcher picture and the logo from the Blender source; the editor preview comes from `hemtt photoshoot`
- `workshop/steam_description.md`: the Steam Workshop description, used by `hemtt publish`

Binaries are stored with Git LFS (`git lfs install` before cloning). Build with `hemtt build`, test with `hemtt launch`, which opens the VR test mission `.hemtt/missions/t87_test.VR` in the editor (press Play): both versions to crew, range and mil-scale targets, sensor and datalink targets, and a row of vehicles at doubling distances for the LODs; the layout is described at the top of its `init.sqf`. `hemtt launch ace` does the same with ACE3 loaded, `hemtt launch mts` with ACE3 and MTS Enhanced, `hemtt launch acre` with ACE3 and ACRE2.

## Credits

- 3D model: [Type 87 ARV](https://sketchfab.com/3d-models/c99364afb13d4e3d8f4fb83c66dd8c12) by Mikhail_Zelenov, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: split into animated parts, reduced polygon count, added Arma LODs, converted textures.

## License

The code and configs are licensed under the [MIT License](./LICENSE). The model and textures are adapted from a CC BY 4.0 model and shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see [Credits](#credits).
