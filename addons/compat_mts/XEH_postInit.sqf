#include "script_component.hpp"

if (!hasInterface) exitWith {};

// MTS map on the left side door and the front glacis. mts_map_fnc_placeMapOnVehicle adds the
// action to the exact class only (no inheritance), so every placeable class is listed. Both
// share the model, so the spots fit both. Offsets and vectors are model coordinates measured in
// game with mts_map_fnc_getPlaceMapOnVehicleParams (Arma recentres the model, Blender values
// don't fit). That function returns world vectors and the vehicle was turned when measuring, so
// they were turned back into the model: up is the plate's normal (door: out to the left, 21° up;
// glacis: forward, 25° from vertical), dir lies level across the plate.
private _spots = [
    [[-1.29483, -0.785156, -0.580101], [[-0.0068, 0.9998, -0.0172], [-0.9296, 0, 0.3686]]], // left side door
    [[-0.00895691, 2.31348, -0.325417], [[1, 0, 0], [0, 0.4229, 0.9062]]]                    // front glacis
];

{
    private _class = _x;
    {
        _x params ["_offset", "_vectorDirAndUp"];
        [_class, _offset, _vectorDirAndUp] call mts_map_fnc_placeMapOnVehicle;
    } forEach _spots;
} forEach ["t87_type87_b", "t87_type87_kai_b"];
