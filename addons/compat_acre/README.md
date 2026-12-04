# compat_acre

[ACRE2](https://github.com/IDI-Systems/acre2) support for the Type 87 RCV. Loaded only when ACRE's rack and intercom components are (`skipWhenMissingDependencies`). Racks and the infantry phone are used through the ACE interaction menu, so ACRE needs ACE for them.

- Everything is on `t87_type87_base`, so both versions get it. It builds on what ACRE gives every `Wheeled_APC_F` (its `sys_rack` and `sys_intercom` `CfgVehicles.hpp`): a crew intercom (`Intercom_1`, all crew seats, commander as master) and `Rack_1`, a PRC-117F in a VRC-103 rack wired to that intercom.
- `Rack_1` is opened from driver, commander and gunner to `"crew"`, which in ACRE also covers non-FFV turrets, so both observers. The front observer is the real vehicle's radio operator; the rear observer gets radio access as the TODO planned.
- `Rack_2` inherits `Rack_1`: a second PRC-117F in a VRC-103 rack, for the crew and on the intercom, with its own name. The real radios aren't named in the sources, but the vehicle has antennas on both turret sides (`docs/research.md`), so two sets.
- Infantry phone (`acre_hasInfantryPhone`) at the rear left: lets infantry outside talk on the crew intercom. Its position is in model coordinates and measured in game (Arma recentres the model, so Blender values don't fit).
- There is no cargo, so no passenger intercom.
