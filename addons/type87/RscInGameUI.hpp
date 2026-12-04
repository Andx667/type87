class RscPicture;
class RscText;
class RscInGameUI {
    class RscUnitInfo;
    // Real version's sight readouts: the turret position (a mechanical indicator on the real
    // vehicle), the gunner's hand-set sight range and the commander's laser range; no heading,
    // target speed or modes. Both sit on the black outside the round eyepiece.
    // The indicator is copied from the Gorgon's RscOptics_APC_Wheeled_03_gunner, with the
    // controls group's offset added to its position, then moved left onto the black outside the
    // real gunner's round eyepiece.
    class GVAR(RscOptics_commander): RscUnitInfo {
        idd = 300;
        controls[] = {"TurretIndicator", "Distance"};
        class TurretIndicator: RscPicture {
            idc = 206;
            type = 105;
            textSize = "0.02 * SafezoneH";
            style = 0;
            color[] = {0.95, 0.95, 0.95, 1};
            x = "1.5 * (0.01875 * SafezoneH) + (SafezoneX + ((SafezoneW - SafezoneH) / 2))";
            y = "10.5 * (0.025 * SafezoneH) + SafezoneY";
            w = "7 * (0.01875 * SafezoneH)";
            h = "7 * (0.025 * SafezoneH)";
            imageHull = "A3\Ui_f\data\IGUI\RscIngameUI\RscOptics\turretIndicatorHull_AAF.paa";
            imageTurret = "A3\Ui_f\data\IGUI\RscIngameUI\RscOptics\turretIndicatorTurret_RWS.paa";
            imageObsTurret = "A3\Ui_f\data\IGUI\RscIngameUI\RscOptics\turretIndicatorObsTurret_RWS.paa";
            imageGun = "#(rgb,8,8,3)color(0,0,0,0)";
        };
        // Laser range (Lase range key), as in the Gorgon's commander readout.
        class Distance: RscText {
            idc = 198;
            style = 0;
            sizeEx = "0.032 * SafezoneH";
            shadow = 0;
            font = "EtelkaMonospacePro";
            text = "";
            x = "50.5 * (0.01875 * SafezoneH) + (SafezoneX + ((SafezoneW - SafezoneH) / 2))";
            y = "12 * (0.025 * SafezoneH) + SafezoneY";
            w = "5 * (0.01875 * SafezoneH)";
            h = "1.2 * (0.025 * SafezoneH)";
        };
    };
    class GVAR(RscOptics_gunner): GVAR(RscOptics_commander) {
        controls[] = {"CA_Zeroing", "TurretIndicator"};
    };
};
