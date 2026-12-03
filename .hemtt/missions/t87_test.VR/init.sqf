/*
 * Type 87 test mission (VR, single player). Everything but the player is created here, so the
 * layout is easy to read and change; open it with `hemtt launch test` and press Play.
 *
 * At the start:  both versions, empty, facing north, to crew.
 * North:         range targets (VR MRAP) at 100-1200 m, 1 m cubes at 100 and 200 m for the mil
 *                scale (10 and 5 mils wide), and crewed OPFOR trucks at 0.6-2.8 km for the
 *                sensors (thermal 3 km, day 2 km).
 * North-east:    a crewed Kai, 250 m east of the start, watching two more trucks to its
 *                north-east: they are outside your Kai's sensor cone while its turret faces
 *                north, so they show up on your sensor screen only through the datalink.
 * West:          the LOD row, the Type 87 RCV at 10-1280 m from a viewpoint, each twice as far
 *                as the one before.
 * Nothing in the mission shoots: the crews have their targeting turned off.
 */
if (!isServer) exitWith {};

private _origin = [2000, 2000, 0];
private _start = _origin getPos [10, 180];
private _lodView = _origin getPos [150, 270];
missionNamespace setVariable ["t87_test_start", _start];
missionNamespace setVariable ["t87_test_lodView", _lodView];

private _fnc_vehicle = {
    params ["_type", "_pos", "_dir"];
    private _vehicle = createVehicle [_type, _pos, [], 0, "CAN_COLLIDE"];
    _vehicle setDir _dir;
    _vehicle setPosATL [_pos select 0, _pos select 1, 0];
    _vehicle
};

private _fnc_crewed = {
    params ["_type", "_pos", "_dir"];
    private _vehicle = [_type, _pos, _dir] call _fnc_vehicle;
    createVehicleCrew _vehicle;
    private _group = group effectiveCommander _vehicle;
    _group setBehaviour "CARELESS";
    _group setCombatMode "BLUE";
    {
        _x disableAI "MOVE";
        _x disableAI "AUTOTARGET";
        _x disableAI "TARGET";
    } forEach crew _vehicle;
    _vehicle
};

private _fnc_marker = {
    params ["_name", "_pos", "_text", ["_type", "mil_dot"], ["_color", "ColorBlack"]];
    private _marker = createMarkerLocal [_name, _pos];
    _marker setMarkerTypeLocal _type;
    _marker setMarkerColorLocal _color;
    _marker setMarkerText _text;
};

// Both versions
["t87_type87_b", _origin getPos [8, 270], 0] call _fnc_vehicle;
["t87_type87_kai_b", _origin getPos [8, 90], 0] call _fnc_vehicle;
["t87_real", _origin getPos [8, 270], "Type 87 RCV", "mil_start", "ColorBlue"] call _fnc_marker;
["t87_kai", _origin getPos [8, 90], "Type 87 RCV Kai", "mil_start", "ColorBlue"] call _fnc_marker;
player setPosATL _start;
player setDir 0;

// Range targets and the mil scale
{
    ["Land_VR_Target_MRAP_01_F", _origin getPos [_x, 345], 270] call _fnc_vehicle;
    [format ["t87_range_%1", _x], _origin getPos [_x, 345], format ["%1 m", _x]] call _fnc_marker;
} forEach [100, 200, 400, 800, 1200];
{
    _x params ["_distance", "_mils"];
    ["Land_VR_Shape_01_cube_1m_F", _origin getPos [_distance, 335], 0] call _fnc_vehicle;
    [format ["t87_cube_%1", _distance], _origin getPos [_distance, 335], format ["1 m cube, %1 m (%2 mils)", _distance, _mils]] call _fnc_marker;
} forEach [[100, 10], [200, 5]];

// Sensor targets
{
    _x params ["_distance", "_bearing", "_text"];
    ["O_Truck_03_covered_F", _origin getPos [_distance, _bearing], 90] call _fnc_crewed;
    [format ["t87_sensor_%1", _distance], _origin getPos [_distance, _bearing], _text, "mil_triangle", "ColorOPFOR"] call _fnc_marker;
} forEach [
    [600, 2, "Truck 0.6 km"],
    [1200, -3, "Truck 1.2 km"],
    [2000, 3, "Truck 2 km (day sensor limit)"],
    [2800, -2, "Truck 2.8 km (thermal only)"]
];

// Datalink partner and its targets
private _partnerPos = _origin getPos [250, 90];
["t87_type87_kai_b", _partnerPos, 45] call _fnc_crewed;
["t87_partner", _partnerPos, "Kai with crew (datalink)", "mil_start", "ColorBLUFOR"] call _fnc_marker;
{
    _x params ["_distance", "_bearing"];
    ["O_Truck_03_covered_F", _partnerPos getPos [_distance, _bearing], 0] call _fnc_crewed;
    [format ["t87_datalink_%1", _distance], _partnerPos getPos [_distance, _bearing], "Truck seen by the other Kai", "mil_triangle", "ColorOPFOR"] call _fnc_marker;
} forEach [[900, 45], [1500, 50]];

// LOD row: side-on to the viewpoint, fanned out so they don't hide each other
{
    private _pos = _lodView getPos [_x, 270 + (_forEachIndex - 3.5) * 5];
    ["t87_type87_b", _pos, 0] call _fnc_vehicle;
    [format ["t87_lod_%1", _x], _pos, format ["%1 m", _x]] call _fnc_marker;
} forEach [10, 20, 40, 80, 160, 320, 640, 1280];
["t87_lodview", _lodView, "LOD viewpoint (look west)", "mil_start", "ColorGreen"] call _fnc_marker;

setViewDistance 4000;
setObjectViewDistance [4000, 100];

// Zeus, to move things around (needs no extra mod; Zeus Enhanced is in the launch profile)
private _curator = (createGroup sideLogic) createUnit ["ModuleCurator_F", [0, 0, 0], [], 0, "NONE"];
_curator setVariable ["Addons", 3, true];
player assignCurator _curator;
_curator addCuratorEditableObjects [vehicles + allUnits, true];

player addAction ["Teleport: start", {
    player setPosATL t87_test_start;
    player setDir 0;
}, nil, 1.5, false];
player addAction ["Teleport: LOD viewpoint", {
    player setPosATL t87_test_lodView;
    player setDir 270;
}, nil, 1.5, false];
player addAction ["Day / night", {
    skipTime 12;
}, nil, 1.5, false];
player addAction ["Repair, refuel and rearm the Type 87s", {
    {
        _x setDamage 0;
        _x setFuel 1;
        _x setVehicleAmmo 1;
    } forEach (vehicles select {(typeOf _x) find "t87_" == 0});
}, nil, 1.5, false];

systemChat "Type 87 test: both versions ahead of you, the LOD viewpoint to the west (see the map; actions in the scroll menu, Zeus on its key).";
