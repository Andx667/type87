# TODO

## Planned

- [ ] Research real-life values (dimensions, mass, engine, gearbox, speed, armour, optics, ammunition); first pass in [docs/research.md](docs/research.md), open questions listed there
- [ ] Two versions on the same model: the real Type 87 (`t87_type87_b`, 1987 technology) and the fictional "Type 87 RCV Kai" (`t87_type87_kai_b`, Arma's 2035 electronics). Electronics only: same model, weapons, ammunition and smoke (2x3). JGSDF only for now; NATO with other camouflage later
  - Classes: `t87_type87_base` (hidden) holds everything shared, set up as the real version; `t87_type87_b` = real; `t87_type87_kai_base` (hidden) / `t87_type87_kai_b` override the modern systems only. Rangefinder and lead belong to the weapon in Arma, so two cannon classes: `t87_autocannon_25mm` (real, no fire control) and a Kai copy with fire control
  - Both: real rate of fire (600 rds/min; currently the vanilla 30 mm's 200)

  | System | Real (1987) | Kai (2035) |
  | --- | --- | --- |
  | Gunner sight | day + image intensifier (NVG), no thermal | day, NVG, thermal (current Gorgon sight) |
  | Sight picture | 3x/8x, aim chevron with lead ticks (`tools/optics/`), no digital readout | Gorgon reticle and readout |
  | Ranging | manual sight settings (Page Up/Down), no laser rangefinder | laser rangefinder, automatic zeroing |
  | Lead | none | fire control computes lead |
  | Stabilisation | none (production vehicles have none) | 2-axis |
  | Commander | day sight (5x/12x, gunner's reticle) + periscopes, laser rangefinder (gameplay), no night vision | own thermal sight with rangefinder |
  | Driver | 3 periscopes + passive night device (NVG) | same + thermal, rear view camera (step 5) |
  | Observers | periscopes, day only | periscopes with NVG |
  | Missile warning | off (`incomingMissileDetectionSystem = 0`) | on (vanilla) |
  | Sensors, datalink | none | visual and IR sensors, sends and receives targets, reports own position |
  | Screen panels (sensors, minimap, crew) | none | vanilla |
  | Crew readout (`unitInfoType`) | `RscUnitInfoTank`: speed, damage boxes | same |
  | Driver readout (`driverWeaponsInfoType`) | none: no compass | Slammer driver's `RscOptics_MBT_01_driver` (horizontal compass, heading, turret position) |
  | Sight readouts (`turretInfoType`) | gunner: hand-set sight distance; commander: laser range | Gorgon readouts |
  | GPS / minimap (`enableGPS`) | off | on |

  - [x] 1. Split the classes, add the Kai's display name (no behaviour change)
  - [x] 2. Strip the real version: no thermal, no rangefinder/fire control, no stabilisation, missile warning off, panels removed, GPS off, NVG for gunner and driver; real rate of fire. Kai: thermal for the driver, NVG for the observers
  - [x] 2a. Driver compass: it comes from the vehicle's `driverWeaponsInfoType` (as PzGrenBtl 402 sets for drivers), not `unitInfoType` or a vehicle-level `turretInfoType` (tried first: no compass). The real version sets none; the Kai uses the Slammer driver's readout
  - [x] 3a. Minimal sight readouts for the real version (`t87_type87_RscOptics_gunner`/`_commander`: turret indicator, gunner also the sight range, commander the laser range)
  - [x] 3. Real gunner reticle: 3x and 8x (no source for the magnification), aim chevron with lead ticks; mil scale to check in game
  - [x] 4. Kai systems: sensors and datalink. Vanilla APCs (Gorgon, Marshall) have neither; the Kai gets the vanilla IR (3 km) and visual (2 km) sensor templates, 60° × 40°, following the gun (`animDirection = "otochlaven"`), the datalink component and `receiveRemoteTargets`/`reportRemoteTargets`/`reportOwnPosition`
  - [x] 5. Driver rear view camera for the Kai. Vanilla screen panels (`TransportFeedDisplayComponent`) only show a crew member's view or a missile camera, and `RenderTargets` needs a screen in a driver view LOD, which the model doesn't have; so it is scripted: a local camera on the memory point `rearcamera` renders into a framed picture on screen (`fnc_rearCamera`), with scroll-menu entries, and it opens by itself when reversing (`fnc_rearCameraUpdate`)
  - [x] 6. Docs (player guide with both versions, research.md), changelog
  - [x] 7. Test both in game
- [x] Hideable external gear: in the garage and Eden's "Edit vehicle appearance", and taken off with ACE's animation interaction
  - Gear on the model (Blender coordinates, front = +Y): two jerry cans on the rear plate, centre (x ≈ 0, y ≈ -2.75, z ≈ 1.2 and 1.7); tools on the left hull side above the wheels: two long bars (crowbar / pick handle, y ≈ 0 to 1.2) and a pick or sledgehammer hanging vertically at the rear (y ≈ -2.4); a coiled orange tow cable on the left side (y ≈ -1.8 to -2.1). The rear ladder (right, x ≈ 0.5) stays, it's part of the hull. Check the right side and the front for more before starting
  - Model: split each group out of the hull by loose parts into its own named selection (`gear_jerrycans`, `gear_tools`, `gear_cable`) in LODs 1, 2, 4 and 8 (also Fire Geometry if it's in there), plus a memory point per group (`gear_*_pos`) for the ACE action
  - `model.cfg`: one `type = "hide"` animation per group, source `hide_<group>`, `hideValue = 1`
  - Config (main addon): `AnimationSources` `hide_<group>` with `source = "user"`, `animPeriod = 0`, `initPhase = 0` and a `displayName` (stringtable), so they show up in the garage. Optionally `animationList[]` to randomise
  - ACE (subaddon `addons/compat_ace/`, `skipWhenMissingDependencies = 1`): `class ace_interaction_anims` with one class per source: `phase = 1`, `selections[] = {"gear_*_pos"}` (memory points avoid Arma's model recentring offset), `items[]`, `name`, `text`, `duration`. Items: tools → `ACE_EntrenchingTool` (no ACE pick or crowbar), cable → an ACE rope (`ACE_rope*`, for ACE towing); jerry cans → check what `ace_refuel` spawns as a usable jerry can (`Land_CanisterFuel_F` with fuel?), otherwise leave them garage-only
  - Reference: [ACE interaction menu framework, animation interactions](https://ace3.acemod.org/wiki/framework/interactionmenu-framework)
  - [x] Jerry cans and the shovel (left side, above the rear wheels): selections `gear_jerrycan_1`/`gear_jerrycan_2`/`gear_shovel` by `tools/gear/build_gear.py`, sources `t87_hide_jerrycan_1`/`t87_hide_jerrycan_2`/`t87_hide_shovel`, ACE actions in `compat_ace` (one `Land_CanisterFuel_F` per can on the ground, `ACE_EntrenchingTool`)
  - [x] Garage only (no ACE action): the axe below the shovel, the pick head at the rear corner (the "pick or sledgehammer" above), the two long bars, the antenna whips, the mirrors and the headlight wire guards. There is no tow cable on the model: the orange coil is the shovel's handle. The right side has only handles and fittings, the rear deck no stowed gear
- [x] Non-Japanese generic camouflage pattern: paint schemes JGSDF without markings, US woodland, green and desert (`TextureSources`, built by `tools/camo/`)
- [x] ACE integration where possible (`addons/compat_ace/`: gear actions, hunter-killer on the Kai, cook-off from the turret hatches; the rest is ACE's `Wheeled_APC_F` default)
- [x] ACRE integration where possible (`addons/compat_acre/`: crew intercom, two PRC-117F for the whole crew, infantry phone)
- [x] [MTS Enhanced](https://github.com/Metis-Team/mts_enhanced) map on the hull, as the optional subaddon `addons/compat_mts/`
  - [x] Left side door and front glacis (`addons/compat_mts/`, values measured in game; how they were measured is in its README)

## Open from the first build

- [ ] Test in game: wheel spin, suspension and steering direction, ride height, handling, top speed
- [ ] Test in game: turret and gun limits, muzzle and coax positions, commander sight, textures (normal maps, shine)
- [x] Armour: Hit-points LOD, armour materials and component selections in the Fire Geometry, `HitPoints` config
- [ ] Test in game: armour against 7.62 mm and 12.7 mm (front, side, rear), engine and fuel hits from the rear, wheel and turret damage, crew survival against RPGs
- [x] Get-in points at the real doors (left between axles 2 and 3, right between axles 1 and 2)
- [x] Rear observer: view like the driver's, but facing rearwards; access to the radios (ACRE)
- [x] Crew (the real vehicle carries its crew of five and no passengers, so no passenger seats)
  - [x] Seat proxies for the driver and both observers (in the hull's central keel, see `addons/type87/README.md`)
  - Not planned: turning out for the driver and front observer. The driver's opening lid is small and lies right under the gun; for the front observer it was built and dropped, because the only fitting vanilla turned-out pose is seated with the knees forward, so either the knees go through the glacis or the body sits too low and too far back in the hatch
  - Not planned: interior and view LODs
- [x] Own editor preview (generated with `hemtt photoshoot`)
- [x] LOD 4 (`4.000 Resolution`) is badly broken up by the reduction (hull and wheels); rebuild it from LOD 2 (`tools/lods/build_lods.py`, which also rebuilds LOD 8 from LOD 4)
- [x] Once published on the Workshop: its ID in `meta.cpp` and a Workshop badge in the README
