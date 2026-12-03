#include "script_component.hpp"

if (!hasInterface) exitWith {};

// Rear view camera: watch for reversing while the player drives a vehicle that has one
["vehicle", FUNC(rearCameraUpdate), true] call CBA_fnc_addPlayerEventHandler;
["turret", FUNC(rearCameraUpdate), true] call CBA_fnc_addPlayerEventHandler;
