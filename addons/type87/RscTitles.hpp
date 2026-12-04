// Kai: the driver's rear view camera (fnc_rearCamera): the camera picture (render-to-texture,
// set by the function) in a frame, bottom centre. Units are square on screen; the frame texture
// (tools/rearcamera/frame_texture.py) is drawn for this 17.2 x 13.2 frame with a 0.6 bezel.
class RscTitles {
    class GVAR(RscRearCamera) {
        idd = -1;
        duration = 1e+011;
        fadeIn = 0;
        fadeOut = 0;
        onLoad = QUOTE(uiNamespace setVariable [ARR_2(QQGVAR(rearCameraDisplay),_this select 0)]);
        class controls {
            class Picture: RscPicture {
                idc = 1;
                text = "";
                x = "(SafezoneX + SafezoneW / 2) - 8 * (0.01875 * SafezoneH)";
                y = "SafezoneY + SafezoneH - 13.6 * (0.025 * SafezoneH)";
                w = "16 * (0.01875 * SafezoneH)";
                h = "12 * (0.025 * SafezoneH)";
            };
            class Frame: RscPicture {
                idc = 2;
                text = QPATHTOF(data\ui\t87_rearcamera_frame_ca.paa);
                x = "(SafezoneX + SafezoneW / 2) - 8.6 * (0.01875 * SafezoneH)";
                y = "SafezoneY + SafezoneH - 14.2 * (0.025 * SafezoneH)";
                w = "17.2 * (0.01875 * SafezoneH)";
                h = "13.2 * (0.025 * SafezoneH)";
            };
        };
    };
};
