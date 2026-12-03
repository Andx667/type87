#include "..\script_component.hpp"
/*
 * Author: Andx
 * Opens or closes the rear view camera of the vehicle the player drives: a camera on the memory
 * point "rearcamera", looking towards "rearcamera_dir", rendered into a small framed picture
 * (RscTitles t87_type87_RscRearCamera). Local; needs picture-in-picture enabled in the video options.
 *
 * Arguments:
 * 0: Vehicle <OBJECT>
 * 1: Open (true) or close (false) <BOOL> (default: true)
 * 2: By the reverse watch (true) or by the player (false) <BOOL> (default: false)
 *
 * Return Value:
 * None
 *
 * Example:
 * [vehicle player, true] call t87_type87_fnc_rearCamera
 *
 * Public: No
 */

params [["_vehicle", objNull, [objNull]], ["_open", true, [true]], ["_auto", false, [false]]];

if (!_open) exitWith {
    if (isNull GVAR(rearCameraCam)) exitWith {};
    GVAR(rearCameraCam) cameraEffect ["Terminate", "Back", QGVAR(rearCamera)];
    camDestroy GVAR(rearCameraCam);
    GVAR(rearCameraCam) = objNull;
    QGVAR(rearCamera) cutText ["", "PLAIN"];
    // Closed by hand while reversing: don't reopen it at once
    if (!_auto) then {
        GVAR(rearCameraHeld) = true;
    };
};

if (!isNull GVAR(rearCameraCam) || {isNull _vehicle}) exitWith {};

private _from = _vehicle selectionPosition ["rearcamera", "Memory"];
private _dir = vectorNormalized ((_vehicle selectionPosition ["rearcamera_dir", "Memory"]) vectorDiff _from);
private _up = (_dir vectorCrossProduct [0, 0, 1]) vectorCrossProduct _dir;

private _camera = "camera" camCreate (_vehicle modelToWorld _from);
_camera attachTo [_vehicle, [0, 0, 0], "rearcamera"];
_camera setVectorDirAndUp [_dir, _up];
_camera cameraEffect ["Internal", "Back", QGVAR(rearCamera)];
_camera camSetFov 1;
_camera camCommit 0;
QGVAR(rearCamera) setPiPEffect [0];

QGVAR(rearCamera) cutRsc [QGVAR(RscRearCamera), "PLAIN", 0, false];
private _display = uiNamespace getVariable [QGVAR(rearCameraDisplay), displayNull];
(_display displayCtrl 1) ctrlSetText format ["#(argb,512,512,1)r2t(%1,1.333)", QGVAR(rearCamera)];

GVAR(rearCameraCam) = _camera;
GVAR(rearCameraAuto) = _auto;
GVAR(rearCameraHeld) = false;
