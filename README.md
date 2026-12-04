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
    <br>
    <img src="https://img.shields.io/github/actions/workflow/status/Andx667/type87/check.yml?style=flat-square&label=Check" alt="Check">
    <img src="https://img.shields.io/github/actions/workflow/status/Andx667/type87/validate.yml?style=flat-square&label=Validate" alt="Validate">
</p>

__Requires__ [CBA_A3](https://github.com/CBATeam/CBA_A3).

__Type 87 RCV__ (T87) adds the Japan Ground Self-Defense Force's Type 87 reconnaissance and patrol vehicle (87式偵察警戒車): a 6x6 armoured car with a 25 mm Oerlikon autocannon and a 7.62 mm coaxial machine gun.

The project is entirely __open-source__ and any contributions are welcome.

Vehicle guide (crew seats, weapons, what isn't done yet): [docs/type87.md](./docs/type87.md)
Discord: <https://discord.gg/ag4v6kxYAa>

## Features

- Type 87 RCV for BLUFOR, faction JGSDF, in Eden and Zeus
- Crew of five like the real vehicle: driver, gunner, commander, front observer and a rear observer looking rearwards
- 25 mm Oerlikon KBA with HEI-T and APDS-T belts (400 rounds) and a coaxial 7.62 mm machine gun (4,000 rounds)
- Gunner and commander turn out and use their own weapons and binoculars
- Smoke launchers, and an 84 mm recoilless rifle (MAAWS) in the cargo, as the real crew carries one
- Driving values from the real vehicle: 15 t, 305 PS, six forward gears, 100 km/h, not amphibious

## Contributing

For new contributors, see the [Contributing Setup & Guidelines](./.github/CONTRIBUTING.md). Open work is in [TODO.md](./TODO.md), the real vehicle's values in [docs/research.md](./docs/research.md).

Repository layout:

- `addons/main/`: mod version and shared macros
- `addons/type87/`: vehicle config, `model.cfg`, P3D and textures (`data/`)
- `type87_work.blend`: Blender source. Collection `Type87` holds the separated parts, collection `P3D` the LODs exported with Arma 3 Object Builder
- `source/textures/`: the download's textures, unchanged; `tools/convert_textures.py` turns them into Arma's `_co`, `_nohq`, `_smdi` and `_as`
- `source/camo/`: pattern noise baked into the hull textures' UV layout by `tools/camo/bake_noise.py`; `tools/camo/build_camo.py` removes the markings and builds the paint schemes from it
- `tools/armour/build_armour.py`: builds the Fire Geometry (armour plates, engine, fuel tank) and the Hit-points LOD in the Blender source
- `tools/promo/build_promo.py`: renders the promo images, the launcher picture, the logo and the editor preview from the Blender source

Binaries are stored with Git LFS (`git lfs install` before cloning). Build with `hemtt build`, test with `hemtt launch`, which opens the VR test mission `.hemtt/missions/t87_test.VR` in the editor (press Play): both versions to crew, range and mil-scale targets, sensor and datalink targets, and a row of vehicles at doubling distances for the LODs; the layout is described at the top of its `init.sqf`. `hemtt launch ace` does the same with ACE3 loaded, `hemtt launch mts` with ACE3 and MTS Enhanced, `hemtt launch acre` with ACE3 and ACRE2.

## Credits

- 3D model: [Type 87 ARV](https://sketchfab.com/3d-models/c99364afb13d4e3d8f4fb83c66dd8c12) by Mikhail_Zelenov, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: split into animated parts, reduced polygon count, added Arma LODs, converted textures.

## License

The code and configs are licensed under the [MIT License](./LICENSE). The model and textures are adapted from a CC BY 4.0 model and shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see [Credits](#credits).
