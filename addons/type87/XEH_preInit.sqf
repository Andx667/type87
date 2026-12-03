#include "script_component.hpp"

ADDON = false;

#include "XEH_PREP.hpp"

// Rear view camera state, local to this machine (see fnc_rearCamera)
GVAR(rearCameraCam) = objNull;  // the open camera, or objNull
GVAR(rearCameraAuto) = false;   // opened by reversing, so it closes when driving forward
GVAR(rearCameraHeld) = false;   // closed by hand while reversing: stays closed until reversing ends
GVAR(rearCameraPFH) = -1;       // the reverse watch, while the player drives a vehicle with a rear camera

ADDON = true;
