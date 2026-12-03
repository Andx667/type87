#include "..\script_component.hpp"
/*
 * Author: Andx
 * Starts the reverse watch while the player drives a vehicle with a rear view camera (config
 * t87_type87_rearCamera = 1), otherwise stops it and closes the camera. The watch opens the camera
 * when the vehicle reverses and closes it again when it drives forward, unless the player opened
 * it; closed by hand while reversing, it stays closed until reversing ends.
 * Called by the CBA player events "vehicle" and "turret".
 *
 * Arguments:
 * None (the player event's arguments are ignored)
 *
 * Return Value:
 * None
 *
 * Example:
 * call t87_type87_fnc_rearCameraUpdate
 *
 * Public: No
 */

if (GVAR(rearCameraPFH) != -1) then {
    [GVAR(rearCameraPFH)] call CBA_fnc_removePerFrameHandler;
    GVAR(rearCameraPFH) = -1;
};
[objNull, false, true] call FUNC(rearCamera);

private _vehicle = vehicle player;
if (driver _vehicle != player || {getNumber (configOf _vehicle >> QGVAR(rearCamera)) != 1}) exitWith {};

GVAR(rearCameraPFH) = [{
    params ["_vehicle", "_handle"];

    if (!alive _vehicle || {driver _vehicle != player}) exitWith {
        [_handle] call CBA_fnc_removePerFrameHandler;
        GVAR(rearCameraPFH) = -1;
        [objNull, false, true] call FUNC(rearCamera);
    };

    private _speed = (velocityModelSpace _vehicle) select 1;
    if (_speed > -0.5) then {
        GVAR(rearCameraHeld) = false;
    };
    if (isNull GVAR(rearCameraCam)) then {
        if (_speed < -0.5 && {!GVAR(rearCameraHeld)}) then {
            [_vehicle, true, true] call FUNC(rearCamera);
        };
    } else {
        if (GVAR(rearCameraAuto) && {_speed > 1}) then {
            [_vehicle, false, true] call FUNC(rearCamera);
        };
    };
}, 0.2, _vehicle] call CBA_fnc_addPerFrameHandler;
