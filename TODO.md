# TODO

## Planned

- [ ] Research real-life values (dimensions, mass, engine, gearbox, speed, armour, optics, ammunition); first pass in [docs/research.md](docs/research.md), open questions listed there
- [ ] Two variants: a "real" version and a fictional "modernized" version
  - [ ] Real version: period-correct sights, vision modes and fire control
  - [ ] Modernized version: current sights (thermal, FCS) like the vanilla Gorgon
  - [ ] Modernized version: rear view camera for the driver
- [ ] Hideable external gear: in the garage and Eden's "Edit vehicle appearance", and taken off with ACE's animation interaction
  - Gear on the model (Blender coordinates, front = +Y): two jerry cans on the rear plate, centre (x ≈ 0, y ≈ -2.75, z ≈ 1.2 and 1.7); tools on the left hull side above the wheels: two long bars (crowbar / pick handle, y ≈ 0 to 1.2) and a pick or sledgehammer hanging vertically at the rear (y ≈ -2.4); a coiled orange tow cable on the left side (y ≈ -1.8 to -2.1). The rear ladder (right, x ≈ 0.5) stays, it's part of the hull. Check the right side and the front for more before starting
  - Model: split each group out of the hull by loose parts into its own named selection (`gear_jerrycans`, `gear_tools`, `gear_cable`) in LODs 1, 2, 4 and 8 (also Fire Geometry if it's in there), plus a memory point per group (`gear_*_pos`) for the ACE action
  - `model.cfg`: one `type = "hide"` animation per group, source `hide_<group>`, `hideValue = 1`
  - Config (main addon): `AnimationSources` `hide_<group>` with `source = "user"`, `animPeriod = 0`, `initPhase = 0` and a `displayName` (stringtable), so they show up in the garage. Optionally `animationList[]` to randomise
  - ACE (subaddon `addons/compat_ace/`, `skipWhenMissingDependencies = 1`): `class ace_interaction_anims` with one class per source: `phase = 1`, `selections[] = {"gear_*_pos"}` (memory points avoid Arma's model recentring offset), `items[]`, `name`, `text`, `duration`. Items: tools → `ACE_EntrenchingTool` (no ACE pick or crowbar), cable → an ACE rope (`ACE_rope*`, for ACE towing); jerry cans → check what `ace_refuel` spawns as a usable jerry can (`Land_CanisterFuel_F` with fuel?), otherwise leave them garage-only
  - Reference: [ACE interaction menu framework, animation interactions](https://ace3.acemod.org/wiki/framework/interactionmenu-framework)
- [ ] Non-Japanese generic camouflage pattern
- [ ] ACE integration where possible
- [ ] ACRE integration where possible
- [ ] [MTS Enhanced](https://github.com/Metis-Team/mts_enhanced) map on the hull, as the optional subaddon `addons/compat_mts/`
  - MTS's map addon (`mts_map`, needs ACE) adds an ACE action "Place map" to vehicles registered with its public function `mts_map_fnc_placeMapOnVehicle`: `[class, offset, [vectorDir, vectorUp]] call mts_map_fnc_placeMapOnVehicle`. Players outside the vehicle put their map on it; anyone can then open or pick it up. One map per vehicle at a time, so register one point
  - Subaddon: `requiredAddons[] = {"t87_type87", "mts_map"}`, `skipWhenMissingDependencies = 1`; call the function in `XEH_postInit.sqf` (it exits by itself without an interface) for `t87_type87_b` and later variants
  - Point: the front glacis, centred in front of the driver and front observer hatches. The plate is flat and clear of rails and lights over about 0.9 m wide × 0.5 m along the slope, sloping 25° down to the front. In Blender coordinates: centre (0, 2.25, 1.49), up vector (0, 0.42, 0.91), map top towards the hull, `vectorDir` (0, -0.91, 0.42), readable from in front of the vehicle. The 25 mm barrel passes 0.5–0.7 m above it, also at -10° elevation
  - Fallback: rear deck, left of the engine grilles above the rear observer (Blender (-0.55, -2.0, 1.96), flat), but only about 0.4 m wide, so the map overhangs
  - Arma recentres the model (no `autocenter = 0` in the Geometry LOD), so the offset differs from the Blender coordinates: place a map object on the glacis in Eden and read the values with `[vehicle, map] call mts_map_fnc_getPlaceMapOnVehicleParams`

## Open from the first build

- [ ] Test in game: wheel spin, suspension and steering direction, ride height, handling, top speed
- [ ] Test in game: turret and gun limits, muzzle and coax positions, commander sight, textures (normal maps, shine)
- [ ] Armour: Hit-points LOD, armour materials and component selections in the Fire Geometry, `HitPoints` config
- [ ] Get-in points at the real doors (left between axles 2 and 3, right between axles 1 and 2); currently Gorgon-like sides and rear
- [ ] Rear observer: view like the driver's, but facing rearwards; later access to the radios (ACRE)
- [ ] Crew: seat proxies, driver/gunner/commander view LODs, turning out, passenger seats
- [x] Own editor preview (rendered by `tools/promo/build_promo.py`)
- [ ] Own picture and map icon (currently the Gorgon's)
- [ ] Once published on the Workshop: its ID in `meta.cpp` and a Workshop badge in the README
