#include "script_component.hpp"

if (!hasInterface) exitWith {};

// MTS map on the left side door. mts_map_fnc_placeMapOnVehicle adds the action to the exact
// class only (no inheritance), so every placeable class is listed. Both share the model, so
// one position fits both. Offset and vectors are model coordinates measured in game with
// mts_map_fnc_getPlaceMapOnVehicleParams (Arma recentres the model, Blender values don't fit).
// That function returns world vectors and the vehicle was turned when measuring, so they were
// turned back into the model: up is the door plate's normal (out to the left, 21° up), the
// map's top edge points forward.
private _offset = [-1.29483, -0.785156, -0.580101];
private _vectorDirAndUp = [[-0.0068, 0.9998, -0.0172], [-0.9296, 0, 0.3686]];

{
    [_x, _offset, _vectorDirAndUp] call mts_map_fnc_placeMapOnVehicle;
} forEach ["t87_type87_b", "t87_type87_kai_b"];
