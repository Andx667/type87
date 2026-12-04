# compat_mts

[MTS Enhanced](https://github.com/Metis-Team/mts_enhanced) support for the Type 87 RCV. Loaded only when MTS's map component (`mts_map`, which needs ACE) is (`skipWhenMissingDependencies`).

- Map on the hull: `XEH_postInit.sqf` registers two spots, the left side door and the front glacis, with MTS's public `mts_map_fnc_placeMapOnVehicle`, which adds an ACE action "Place map" for players outside the vehicle; anyone can then open or pick up the map.
- The function adds the action to the exact class only (ACE `addActionToClass` without inheritance), so each placeable class is listed (`t87_type87_b`, `t87_type87_kai_b`); a new variant must be added there. Mods building on the Type 87 can call the function for their own classes with the same values.
- The action is local, so it is registered on every machine with an interface.
- Offset and vectors are model coordinates. Arma recentres the model, so they don't match the Blender coordinates: measure them in game. In Eden, place the vehicle without rotation and a map object where the map should lie, disable simulation on both, name them, and run `[veh, map] call mts_map_fnc_getPlaceMapOnVehicleParams` in the debug console. It returns `[class, offset, [vectorDir, vectorUp]]`, but the vectors are world vectors, so they are only right if the vehicle isn't turned. This gives model vectors whatever the rotation: `[typeOf veh, veh worldToModelVisual ASLToAGL getPosASLVisual map, [veh vectorWorldToModelVisual vectorDir map, veh vectorWorldToModelVisual vectorUp map]]`.
- Left side door: on the upper side plate, which leans 21° out from vertical.
- Front glacis: centred in front of the driver and front observer hatches, flat and clear of rails and lights over about 0.9 m × 0.5 m, sloping 25° down to the front, with the 25 mm barrel 0.5–0.7 m above it even at −10° elevation.
- Both maps lie flat on their plate, level across it, reading from in front of the plate. The vectors were measured on a turned vehicle and turned back by hand, taking each plate's normal as having no sideways part (the glacis, by symmetry, faces straight forward; the door plate straight out to the side, as the model's side plates do).
