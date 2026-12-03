#include "script_component.hpp"

class CfgPatches {
    class ADDON {
        name = COMPONENT_NAME;
        author = AUTHOR;
        url = "https://github.com/Andx667/type87";
        requiredVersion = REQUIRED_VERSION;
        requiredAddons[] = {"t87_main", "A3_Ui_F", "A3_Armor_F_Gamma_APC_Wheeled_03", "A3_Weapons_F", "A3_Weapons_F_Tank_Launchers_MRAWS"};
        units[] = {"t87_type87_b", "t87_type87_kai_b"};
        weapons[] = {"t87_autocannon_25mm", "t87_autocannon_25mm_kai"};
        VERSION_CONFIG;
    };
};

#include "CfgEventHandlers.hpp"

class CfgFactionClasses {
    class t87_jgsdf {
        displayName = CSTRING(Faction);
        side = 1;
        priority = 8;
        icon = "\A3\Data_F\cfgFactionClasses_BLU_ca.paa";
    };
};

class RCWSOptics;
class Optics_Armored;
class Optics_Commander_02: Optics_Armored {
    class Wide;
    class Medium;
    class Narrow;
};
class Optics_Gunner_APC_03: Optics_Armored {
    class Wide;
    class Medium;
    class Narrow;
};

class DefaultVehicleSystemsDisplayManagerLeft;
class DefaultVehicleSystemsDisplayManagerRight;
class VehicleSystemsTemplateLeftDriver;
class VehicleSystemsTemplateRightDriver;
class VehicleSystemsTemplateLeftGunner;
class VehicleSystemsTemplateRightGunner;
class VehicleSystemsTemplateLeftCommander;
class VehicleSystemsTemplateRightCommander;
class SensorTemplateIR;
class SensorTemplateVisual;
class SensorTemplateDataLink;

// Real version: no screen panels (minimap, sensors, crew feeds), only the empty one.
#define NO_PANELS \
    class VehicleSystemsDisplayManagerComponentLeft: DefaultVehicleSystemsDisplayManagerLeft { \
        class Components { \
            class EmptyDisplay { \
                componentType = "EmptyDisplayComponent"; \
            }; \
        }; \
    }; \
    class VehicleSystemsDisplayManagerComponentRight: DefaultVehicleSystemsDisplayManagerRight { \
        class Components { \
            class EmptyDisplay { \
                componentType = "EmptyDisplayComponent"; \
            }; \
        }; \
    }

// Kai: the vanilla panels of a crew role plus the sensor screen (the vanilla templates only have
// the camera feeds; the Tigris adds its sensor screen the same way). The right panel opens on it.
#define SENSOR_DISPLAY \
    class SensorDisplay { \
        componentType = "SensorsDisplayComponent"; \
        range[] = {4000, 2000, 1000, 8000}; \
        resource = "RscCustomInfoSensors"; \
    }
#define KAI_PANELS(ROLE) \
    class VehicleSystemsDisplayManagerComponentLeft: VehicleSystemsTemplateLeft##ROLE { \
        class Components: Components { \
            SENSOR_DISPLAY; \
        }; \
    }; \
    class VehicleSystemsDisplayManagerComponentRight: VehicleSystemsTemplateRight##ROLE { \
        defaultDisplay = "SensorDisplay"; \
        class Components: Components { \
            SENSOR_DISPLAY; \
        }; \
    }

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

class CfgVehicles {
    class Car;
    class Car_F: Car {
        class HitPoints {
            class HitHull;
            class HitEngine;
            class HitFuel;
            class HitLFWheel;
            class HitLF2Wheel;
            class HitLMWheel;
            class HitRFWheel;
            class HitRF2Wheel;
            class HitRMWheel;
        };
    };
    class Wheeled_APC_F: Car_F {
        class NewTurret;
        class ViewOptics;
        class Components;
        class Turrets {
            class MainTurret: NewTurret {
                class Components;
                class Turrets {
                    class CommanderOptics;
                };
            };
        };
        class AnimationSources;
    };

    class t87_type87_base: Wheeled_APC_F {
        author = AUTHOR;
        displayName = CSTRING(DisplayName);
        model = QPATHTOF(t87_type87.p3d);
        picture = "\A3\armor_f_gamma\APC_Wheeled_03\data\UI\APC_Wheeled_03_ca.paa";
        icon = "\A3\armor_f_gamma\APC_Wheeled_03\Data\UI\map_APC_Wheeled_03_CA.paa";
        editorSubcategory = "EdSubcat_APCs";
        mapSize = 6.5;
        accuracy = 0.25;

        // Paint schemes (tools/camo/): one selection per texture set (hull, turret and small
        // parts, wheels), switched in the garage and Eden's "Edit vehicle appearance".
        hiddenSelections[] = {"camo1", "camo2", "camo3"};
        hiddenSelectionsTextures[] = {
            QPATHTOF(data\t87_hull1_co.paa),
            QPATHTOF(data\t87_hull2_co.paa),
            QPATHTOF(data\t87_wheels_co.paa)
        };
        class TextureSources {
            class t87_jgsdf {
                displayName = CSTRING(TextureJGSDF);
                author = AUTHOR;
                textures[] = {
                    QPATHTOF(data\t87_hull1_co.paa),
                    QPATHTOF(data\t87_hull2_co.paa),
                    QPATHTOF(data\t87_wheels_co.paa)
                };
                factions[] = {};
            };
            class t87_jgsdf_plain: t87_jgsdf {
                displayName = CSTRING(TextureJGSDFPlain);
                textures[] = {
                    QPATHTOF(data\t87_hull1_plain_co.paa),
                    QPATHTOF(data\t87_hull2_plain_co.paa),
                    QPATHTOF(data\t87_wheels_co.paa)
                };
            };
            class t87_woodland: t87_jgsdf {
                displayName = CSTRING(TextureWoodland);
                textures[] = {
                    QPATHTOF(data\t87_hull1_woodland_co.paa),
                    QPATHTOF(data\t87_hull2_woodland_co.paa),
                    QPATHTOF(data\t87_wheels_woodland_co.paa)
                };
            };
            class t87_green: t87_jgsdf {
                displayName = CSTRING(TextureGreen);
                textures[] = {
                    QPATHTOF(data\t87_hull1_green_co.paa),
                    QPATHTOF(data\t87_hull2_green_co.paa),
                    QPATHTOF(data\t87_wheels_green_co.paa)
                };
            };
            class t87_desert: t87_jgsdf {
                displayName = CSTRING(TextureDesert);
                textures[] = {
                    QPATHTOF(data\t87_hull1_desert_co.paa),
                    QPATHTOF(data\t87_hull2_desert_co.paa),
                    QPATHTOF(data\t87_wheels_desert_co.paa)
                };
            };
        };
        textureList[] = {"t87_jgsdf", 1};

        crew = "B_crew_F";
        typicalCargo[] = {};
        // Both observers are turrets (FrontObserverTurret, ObserverTurret) so they get a periscope view.
        transportSoldier = 0;
        getInAction = "GetInHigh";
        getOutAction = "GetOutHigh";
        memoryPointsGetInDriver = "pos driver";
        memoryPointsGetInDriverDir = "pos driver dir";

        // No crew proxies or view LODs yet: crew stays hidden and looks through optics.
        driverAction = "Driver_APC_Wheeled_03_cannon_F_out";
        driverInAction = "Driver_APC_Wheeled_03_cannon_F_in";
        forceHideDriver = 1;
        driverForceOptics = 1;
        memoryPointDriverOptics = "driverview";
        // Three periscope blocks in the driver's hatch (view masks built by tools/optics/).
        driverOpticsModel = QPATHTOF(t87_optics_driver.p3d);
        // Passive night driving device in place of a day periscope (image intensifier).
        class ViewOptics: ViewOptics {
            visionMode[] = {"Normal", "NVG"};
        };

        // Electronics of the real vehicle (1987); t87_type87_kai_base turns the 2035 systems on.
        unitInfoType = "RscUnitInfoTank";
        incomingMissileDetectionSystem = 0;
        enableGPS = 0;
        class Components: Components {
            NO_PANELS;
        };

        // Type 87: about 15 t, 305 PS (224 kW) at 2,700 rpm, 100 km/h, not amphibious (docs/research.md).
        // peakTorque is set so that the torque curve gives 224 kW at redRpm.
        maxSpeed = 100;
        fuelCapacity = 24;
        canFloat = 0;
        simulation = "carx";
        enginePower = 225;
        peakTorque = 1050;
        maxOmega = 283;
        minOmega = 40;
        idleRpm = 400;
        redRpm = 2700;
        thrustDelay = 0.35;
        brakeIdleSpeed = 1.78;
        normalSpeedForwardCoef = 0.52;
        accelAidForceYOffset = -1.5;
        antiRollbarForceCoef = 20;
        antiRollbarForceLimit = 25;
        antiRollbarSpeedMin = 15;
        antiRollbarSpeedMax = 65;
        dampersBumpCoef = 6;
        differentialType = "all_limited";
        frontRearSplit = 0.5;
        frontBias = 1.3;
        rearBias = 1.3;
        centreBias = 1.3;
        dampingRateFullThrottle = 0.08;
        dampingRateZeroThrottleClutchEngaged = 2;
        dampingRateZeroThrottleClutchDisengaged = 0.05;
        torqueCurve[] = {
            {0, 0},
            {0.5217, 0.719},
            {0.6087, 0.9292},
            {0.6522, 0.9735},
            {0.6739, 1},
            {0.6957, 0.9735},
            {1, 0.7522},
            {2.0435, 0}
        };
        // Real gearbox: manual, 6 forward + 1 reverse; automatic here. D6 gives about 100 km/h at redRpm.
        changeGearMinEffectivity[] = {0.5, 0.15, 0.97, 0.97, 0.97, 0.97, 0.97, 0.985};
        class complexGearbox {
            GearboxRatios[] = {"R1", -4.84, "N", 0, "D1", 4, "D2", 2.9, "D3", 2.1, "D4", 1.52, "D5", 1.1, "D6", 0.8};
            TransmissionRatios[] = {"High", 7.3};
            gearBoxMode = "auto";
            moveOffGear = 1;
            driveString = "D";
            neutralString = "N";
            reverseString = "R";
        };
        switchTime = 0.1;
        latency = 1.4;
        clutchStrength = 30;
        terrainCoef = 1.5;
        turnCoef = 3;
        engineShiftY = 1.1;

        numberPhysicalWheels = 6;
        wheelCircumference = 3.644;
        wheelDestroyRadiusCoef = 0.6;
        wheelDamageThreshold = 0.18;
        wheelDamageRadiusCoef = 0.75;
        class Wheels {
            class L1 {
                side = "left";
                suspTravelDirection[] = {-0.125, -1, 0};
                boneName = "wheel_1_1_damper";
                steering = 1;
                center = "wheel_1_1_center";
                boundary = "wheel_1_1_bound";
                width = "0.38";
                mass = 160;
                MOI = 40;
                dampingRate = 0.1;
                dampingRateDamaged = 1;
                dampingRateDestroyed = 1000;
                // About 0.7 g at full brake (15 t, wheel radius 0.58 m); more pitched the hull onto
                // the front bump stops.
                maxBrakeTorque = 10000;
                maxHandBrakeTorque = 0;
                suspForceAppPointOffset = "wheel_1_1_center";
                tireForceAppPointOffset = "wheel_1_1_center";
                // Stiff enough that braking weight transfer stays within the travel; damper keeps
                // the Gorgon's damping ratio (about 0.76).
                maxCompression = 0.15;
                maxDroop = 0.15;
                sprungMass = 2500;
                springStrength = 130000;
                springDamperRate = 27400;
                longitudinalStiffnessPerUnitGravity = 10000;
                latStiffX = 25;
                latStiffY = 180;
                frictionVsSlipGraph[] = {{0, 1}, {0.5, 1}, {1, 1}};
            };
            class L2: L1 {
                boneName = "wheel_1_2_damper";
                center = "wheel_1_2_center";
                boundary = "wheel_1_2_bound";
                suspForceAppPointOffset = "wheel_1_2_center";
                tireForceAppPointOffset = "wheel_1_2_center";
            };
            class L3: L1 {
                boneName = "wheel_1_3_damper";
                steering = 0;
                center = "wheel_1_3_center";
                boundary = "wheel_1_3_bound";
                suspForceAppPointOffset = "wheel_1_3_center";
                tireForceAppPointOffset = "wheel_1_3_center";
                maxHandBrakeTorque = 250000;
            };
            class R1: L1 {
                side = "right";
                suspTravelDirection[] = {0.125, -1, 0};
                boneName = "wheel_2_1_damper";
                center = "wheel_2_1_center";
                boundary = "wheel_2_1_bound";
                suspForceAppPointOffset = "wheel_2_1_center";
                tireForceAppPointOffset = "wheel_2_1_center";
            };
            class R2: R1 {
                boneName = "wheel_2_2_damper";
                center = "wheel_2_2_center";
                boundary = "wheel_2_2_bound";
                suspForceAppPointOffset = "wheel_2_2_center";
                tireForceAppPointOffset = "wheel_2_2_center";
            };
            class R3: R1 {
                boneName = "wheel_2_3_damper";
                steering = 0;
                center = "wheel_2_3_center";
                boundary = "wheel_2_3_bound";
                suspForceAppPointOffset = "wheel_2_3_center";
                tireForceAppPointOffset = "wheel_2_3_center";
                maxHandBrakeTorque = 250000;
            };
        };

        // Damage model after the vanilla Gorgon (APC_Wheeled_03): the Fire Geometry is a shell of
        // armour plates with the engine and fuel tank inside, each a hit-point component. Lighter
        // than the Gorgon (480), close to the Marid (270).
        armor = 300;
        armorStructural = 5;
        armorLights = 0.1;
        crewExplosionProtection = 0.999;
        damageResistance = 0.00719;
        class HitPoints: HitPoints {
            class HitHull: HitHull {
                armor = 2;
                material = -1;
                armorComponent = "hit_hull";
                name = "hit_hull_point";
                visual = "-";
                passThrough = 1;
                minimalHit = 0.1;
                explosionShielding = 0.2;
                radius = 0.2;
            };
            class HitEngine: HitEngine {
                armor = 1.25;
                material = -1;
                armorComponent = "hit_engine";
                name = "hit_engine_point";
                visual = "-";
                passThrough = 0.1;
                minimalHit = 0.1;
                explosionShielding = 0.5;
                radius = 0.2;
            };
            class HitFuel: HitFuel {
                armor = 0.75;
                material = -1;
                armorComponent = "hit_fuel";
                name = "hit_fuel_point";
                visual = "-";
                passThrough = 0.5;
                minimalHit = 0.1;
                explosionShielding = 0.6;
                radius = 0.2;
            };
            // Six wheels mapped as on the Marid: LF, LF2, LM = wheel_1_1 .. 1_3 (name inherited)
            class HitLFWheel: HitLFWheel {
                armorComponent = "hit_wheel_1_1";
                radius = 0.33;
                armor = -250;
                minimalHit = -0.016;
                explosionShielding = 4;
                passThrough = 0;
            };
            class HitLF2Wheel: HitLF2Wheel {
                armorComponent = "hit_wheel_1_2";
                radius = 0.33;
                armor = -250;
                minimalHit = -0.016;
                explosionShielding = 4;
                passThrough = 0;
            };
            class HitLMWheel: HitLMWheel {
                armorComponent = "hit_wheel_1_3";
                radius = 0.33;
                armor = -250;
                minimalHit = -0.016;
                explosionShielding = 4;
                passThrough = 0;
            };
            class HitRFWheel: HitRFWheel {
                armorComponent = "hit_wheel_2_1";
                radius = 0.33;
                armor = -250;
                minimalHit = -0.016;
                explosionShielding = 4;
                passThrough = 0;
            };
            class HitRF2Wheel: HitRF2Wheel {
                armorComponent = "hit_wheel_2_2";
                radius = 0.33;
                armor = -250;
                minimalHit = -0.016;
                explosionShielding = 4;
                passThrough = 0;
            };
            class HitRMWheel: HitRMWheel {
                armorComponent = "hit_wheel_2_3";
                radius = 0.33;
                armor = -250;
                minimalHit = -0.016;
                explosionShielding = 4;
                passThrough = 0;
            };
        };

        // Two salvos (vanilla SmokeLauncherMag) of six grenades: the real early turret has 3 tubes per side.
        smokeLauncherGrenadeCount = 6;
        smokeLauncherVelocity = 14;
        smokeLauncherOnTurret = 1;
        smokeLauncherAngle = 120;

        class Turrets: Turrets {
            class MainTurret: MainTurret {
                body = "mainTurret";
                gun = "mainGun";
                animationSourceHatch = "hatchGunner";
                // As the Gorgon's turret (replaces NewTurret's hit points)
                class HitPoints {
                    class HitTurret {
                        armor = 1.5;
                        material = -1;
                        armorComponent = "hit_main_turret";
                        name = "hit_main_turret_point";
                        visual = "otocvez";
                        passThrough = 0;
                        minimalHit = 0.1;
                        explosionShielding = 0.2;
                        radius = 0.2;
                        isTurret = 1;
                    };
                    class HitGun {
                        armor = 1.5;
                        material = -1;
                        armorComponent = "hit_main_gun";
                        name = "hit_main_gun_point";
                        visual = "otochlaven";
                        passThrough = 0;
                        minimalHit = 0.1;
                        explosionShielding = 0.4;
                        radius = 0.2;
                        isGun = 1;
                    };
                };
                weapons[] = {"t87_autocannon_25mm", "LMG_coax_ext"};
                magazines[] = {
                    "t87_150Rnd_25mm_HEI_shells_Tracer_Red",
                    "t87_150Rnd_25mm_HEI_shells_Tracer_Red",
                    "t87_50Rnd_25mm_APDS_shells_Tracer_Red",
                    "t87_50Rnd_25mm_APDS_shells_Tracer_Red",
                    "2000Rnd_762x51_Belt_Red",
                    "2000Rnd_762x51_Belt_Red"
                };
                gunBeg = "usti hlavne";
                gunEnd = "konec hlavne";
                memoryPointGun[] = {"usti hlavne3"};
                selectionFireAnim = "";
                minElev = -10;
                maxElev = 45;
                initElev = 0;
                minCamElev = -90;
                maxCamElev = 90;
                // Production vehicles have no gun stabiliser (only the prototype had one).
                stabilizedInAxes = 0;
                commanding = 1;
                // Vanilla poses made for the crew_tank01 proxies in the model (as BWMod's Puma does).
                gunnerAction = "crew_tank01_out";
                gunnerInAction = "crew_tank01_in";
                gunnerGetInAction = "GetInAMV_cargo";
                gunnerGetOutAction = "GetOutLow";
                memoryPointsGetInGunner = "pos gunner";
                memoryPointsGetInGunnerDir = "pos gunner dir";
                // Turned in: sight only (no interior yet). Turned out: own weapon and binoculars.
                forceHideGunner = 0;
                // Turned in the crew sits below the hatch, hidden; the proxies are placed for turning out.
                hideProxyInCombat = 1;
                gunnerForceOptics = 1;
                isPersonTurret = 1;
                personTurretAction = "vehicle_turnout_1";
                LODTurnedOut = 1;
                viewGunnerInExternal = 1;
                minOutElev = -10;
                maxOutElev = 25;
                initOutElev = 0;
                minOutTurn = -90;
                maxOutTurn = 90;
                initOutTurn = 0;
                class ViewGunner {
                    initAngleX = -10;
                    minAngleX = -65;
                    maxAngleX = 85;
                    initAngleY = 0;
                    minAngleY = -150;
                    maxAngleY = 150;
                    initFov = 0.9;
                    minFov = 0.25;
                    maxFov = 1.25;
                };
                inGunnerMayFire = 1;
                outGunnerMayFire = 0;
                memoryPointGunnerOptics = "gunnerview";
                gunnerOpticsModel = "\A3\weapons_f\reticle\Optics_Gunner_02_F";
                turretInfoType = QGVAR(RscOptics_gunner);
                discreteDistance[] = {100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700, 1800, 1900, 2000};
                discreteDistanceInitIndex = 2;
                soundServo[] = {"A3\Sounds_F\vehicles\armor\APC\noises\servo_APC_gunner.wss", 0.39810717, 1, 30};
                soundServoVertical[] = {"A3\Sounds_F\vehicles\armor\APC\noises\servo_APC_gunner_vertical.wss", 0.39810717, 1, 30};
                // Day sight with an image intensifier channel; no thermal.
                class ViewOptics: RCWSOptics {
                    visionMode[] = {"Normal", "NVG"};
                };
                // Two power steps, 3x and 8x (no source for the real magnification). The reticles'
                // lead ticks are drawn for these fovs (tools/optics/mask_texture.py).
                class OpticsIn {
                    class Wide: RCWSOptics {
                        initFov = 0.0833333;
                        minFov = 0.0833333;
                        maxFov = 0.0833333;
                        visionMode[] = {"Normal", "NVG"};
                        gunnerOpticsModel = QPATHTOF(t87_optics_gunner_w.p3d);
                        gunnerOpticsEffect[] = {};
                    };
                    class Narrow: Wide {
                        initFov = 0.03125;
                        minFov = 0.03125;
                        maxFov = 0.03125;
                        gunnerOpticsModel = QPATHTOF(t87_optics_gunner_n.p3d);
                    };
                };
                class Components: Components {
                    NO_PANELS;
                };
                class Turrets: Turrets {
                    class CommanderOptics: CommanderOptics {
                        // Own bones: the vanilla obsTurret/obsGun belong to the rear observer here.
                        body = "comTurret";
                        gun = "comGun";
                        animationSourceBody = "comTurret";
                        animationSourceGun = "comGun";
                        animationSourceHatch = "hatchCommander";
                        memoryPointGunnerOptics = "commanderview";
                        memoryPointGunnerOutOptics = "commanderview";
                        memoryPointsGetInGunner = "pos commander";
                        memoryPointsGetInGunnerDir = "pos commander dir";
                        forceHideGunner = 0;
                        // Turned in the crew sits below the hatch, hidden; the proxies are placed for turning out.
                        hideProxyInCombat = 1;
                        gunnerForceOptics = 1;
                        isPersonTurret = 1;
                        personTurretAction = "vehicle_turnout_1";
                        LODTurnedOut = 1;
                        viewGunnerInExternal = 1;
                        minOutElev = -10;
                        maxOutElev = 25;
                        initOutElev = 0;
                        minOutTurn = -90;
                        maxOutTurn = 90;
                        initOutTurn = 0;
                        class ViewGunner {
                            initAngleX = -10;
                            minAngleX = -65;
                            maxAngleX = 85;
                            initAngleY = 0;
                            minAngleY = -150;
                            maxAngleY = 150;
                            initFov = 0.9;
                            minFov = 0.25;
                            maxFov = 1.25;
                        };
                        gunnerAction = "crew_tank01_out";
                        gunnerInAction = "crew_tank01_in";
                        gunnerGetInAction = "GetInAMV_cargo";
                        gunnerGetOutAction = "GetOutLow";
                        gunnerOpticsModel = "\A3\weapons_f\reticle\Optics_Commander_02_F";
                        turretInfoType = QGVAR(RscOptics_commander);
                        weapons[] = {"SmokeLauncher"};
                        magazines[] = {"SmokeLauncherMag"};
                        minElev = -25;
                        maxElev = 60;
                        minTurn = -360;
                        maxTurn = 360;
                        stabilizedInAxes = 0;
                        // Day sight only, 5x and 12x (a little more than the gunner's, for spotting);
                        // the gunner's reticle drawn for these fovs.
                        class OpticsIn {
                            class Wide: RCWSOptics {
                                initFov = 0.05;
                                minFov = 0.05;
                                maxFov = 0.05;
                                visionMode[] = {"Normal"};
                                gunnerOpticsModel = QPATHTOF(t87_optics_commander_w.p3d);
                                gunnerOpticsEffect[] = {};
                            };
                            class Narrow: Wide {
                                initFov = 0.0208333;
                                minFov = 0.0208333;
                                maxFov = 0.0208333;
                                gunnerOpticsModel = QPATHTOF(t87_optics_commander_n.p3d);
                            };
                        };
                        class Components {
                            NO_PANELS;
                        };
                    };
                };
            };
            // Rear observer: hull rear left, looking rearwards through a fixed periscope just behind the turret.
            class ObserverTurret: NewTurret {
                body = "obsTurret";
                gun = "obsGun";
                gunnerName = CSTRING(RearObserver);
                proxyIndex = 2;
                primaryGunner = 0;
                primaryObserver = 0;
                commanding = 0;
                weapons[] = {};
                magazines[] = {};
                hasGunner = 1;
                isCopilot = 0;
                // Fixed: the bone obsTurret in model.cfg already faces rearwards at 0.
                initTurn = 0;
                minTurn = 0;
                maxTurn = 0;
                initElev = 0;
                minElev = -10;
                maxElev = 20;
                stabilizedInAxes = 0;
                startEngine = 0;
                outGunnerMayFire = 0;
                inGunnerMayFire = 0;
                forceHideGunner = 1;
                gunnerForceOptics = 1;
                memoryPointGunnerOptics = "observerview";
                gunnerOpticsModel = QPATHTOF(t87_optics_observer.p3d);
                gunnerAction = "Commander_APC_Wheeled_03_cannon_F_out";
                gunnerInAction = "Commander_APC_Wheeled_03_cannon_F_in";
                gunnerGetInAction = "GetInAMV_cargo";
                gunnerGetOutAction = "GetOutLow";
                memoryPointsGetInGunner = "pos observer";
                memoryPointsGetInGunnerDir = "pos observer dir";
                class ViewOptics {
                    initAngleX = 0;
                    minAngleX = -30;
                    maxAngleX = 30;
                    initAngleY = 0;
                    minAngleY = -100;
                    maxAngleY = 100;
                    // Wide like the driver's periscope view; the view mask scales with it.
                    initFov = 0.7;
                    minFov = 0.7;
                    maxFov = 0.7;
                    visionMode[] = {"Normal"};
                };
                class ViewGunner: ViewOptics {};
                class Turrets {};
            };
            // Front observer: hull front left, looking ahead through his hatch periscope.
            class FrontObserverTurret: ObserverTurret {
                body = "";
                gun = "";
                gunnerName = CSTRING(FrontObserver);
                proxyIndex = 3;
                initTurn = 0;
                minTurn = 0;
                maxTurn = 0;
                initElev = 0;
                minElev = 0;
                maxElev = 0;
                memoryPointGunnerOptics = "frontobserverview";
                memoryPointsGetInGunner = "pos cargo";
                memoryPointsGetInGunnerDir = "pos cargo dir";
            };
        };

        class AnimationSources: AnimationSources {
            class revolving_cannon {
                source = "revolving";
                weapon = "t87_autocannon_25mm";
            };
            class recoil_source {
                source = "reload";
                weapon = "t87_autocannon_25mm";
            };
            // External gear (hide animations in model.cfg), in the garage and Eden's "Edit vehicle
            // appearance"; ACE's actions to take it off are in compat_ace.
            class t87_hide_jerrycan_1 {
                displayName = CSTRING(HideJerrycan1);
                source = "user";
                animPeriod = 0.001;
                initPhase = 0;
            };
            class t87_hide_jerrycan_2: t87_hide_jerrycan_1 {
                displayName = CSTRING(HideJerrycan2);
            };
            class t87_hide_shovel: t87_hide_jerrycan_1 {
                displayName = CSTRING(HideShovel);
            };
            class t87_hide_axe: t87_hide_jerrycan_1 {
                displayName = CSTRING(HideAxe);
            };
            class t87_hide_pick: t87_hide_jerrycan_1 {
                displayName = CSTRING(HidePick);
            };
            class t87_hide_bars: t87_hide_jerrycan_1 {
                displayName = CSTRING(HideBars);
            };
            class t87_hide_antennas: t87_hide_jerrycan_1 {
                displayName = CSTRING(HideAntennas);
            };
            class t87_hide_mirrors: t87_hide_jerrycan_1 {
                displayName = CSTRING(HideMirrors);
            };
            class t87_hide_guards: t87_hide_jerrycan_1 {
                displayName = CSTRING(HideGuards);
            };
        };

        // Carried in the real vehicle: an 84 mm Carl Gustaf recoilless rifle; the MAAWS stands in for it.
        class TransportWeapons {
            class _xx_launch_MRAWS_olive_F {
                weapon = "launch_MRAWS_olive_F";
                count = 1;
            };
        };
        class TransportMagazines {
            class _xx_MRAWS_HEAT_F {
                magazine = "MRAWS_HEAT_F";
                count = 4;
            };
            class _xx_MRAWS_HE_F {
                magazine = "MRAWS_HE_F";
                count = 2;
            };
        };

        class Exhausts {
            class Exhaust1 {
                position = "exhaust";
                direction = "exhaust_dir";
                effect = "ExhaustsEffectAMV";
            };
        };

        class Reflectors {
            class Left {
                color[] = {1900, 1800, 1700};
                ambient[] = {5, 5, 5};
                position = "light_l";
                direction = "light_l_end";
                hitpoint = "light_l";
                selection = "light_l";
                size = 1;
                innerAngle = 100;
                outerAngle = 179;
                coneFadeCoef = 10;
                intensity = 1;
                useFlare = 1;
                dayLight = 0;
                flareSize = 1;
                class Attenuation {
                    start = 1;
                    constant = 0;
                    linear = 0;
                    quadratic = 0.25;
                    hardLimitStart = 30;
                    hardLimitEnd = 60;
                };
            };
            class Right: Left {
                position = "light_r";
                direction = "light_r_end";
                hitpoint = "light_r";
                selection = "light_r";
            };
        };
        aggregateReflectors[] = {{"Left", "Right"}};

        class Damage {
            tex[] = {};
            mat[] = {};
        };
    };

    class t87_type87_b: t87_type87_base {
        scope = 2;
        scopeCurator = 2;
        side = 1;
        faction = "t87_jgsdf";
        editorPreview = QPATHTOF(data\ui\t87_type87_b.jpg);
    };

    // Fictional modernized version: same vehicle with Arma's 2035 electronics (sights, fire
    // control, sensors). The base class holds the real version; this overrides the electronics.
    class t87_type87_kai_base: t87_type87_base {
        displayName = CSTRING(DisplayNameKai);

        class ViewOptics: ViewOptics {
            visionMode[] = {"Normal", "NVG", "TI"};
            thermalMode[] = {0, 1};
        };
        incomingMissileDetectionSystem = 16;
        enableGPS = 1;
        // Driver's readout: the Slammer driver's horizontal compass, heading and turret position.
        driverWeaponsInfoType = "RscOptics_MBT_01_driver";
        // Datalink: shares and receives targets and reports its position (vanilla APCs have none).
        receiveRemoteTargets = 1;
        reportRemoteTargets = 1;
        reportOwnPosition = 1;
        // Rear view camera for the driver (fnc_rearCamera, memory points rearcamera/rearcamera_dir):
        // scroll-menu entries, and it opens by itself when reversing (fnc_rearCameraUpdate).
        GVAR(rearCamera) = 1;
        class UserActions {
            class GVAR(rearCameraOpen) {
                displayName = CSTRING(RearCameraOpen);
                position = "driverview";
                radius = 5;
                onlyForPlayer = 1;
                showWindow = 0;
                hideOnUse = 1;
                priority = 0.5;
                condition = QUOTE(player == driver this && {isNull GVAR(rearCameraCam)});
                statement = QUOTE([ARR_2(this,true)] call FUNC(rearCamera));
            };
            class GVAR(rearCameraClose): GVAR(rearCameraOpen) {
                displayName = CSTRING(RearCameraClose);
                condition = QUOTE(player == driver this && {!isNull GVAR(rearCameraCam)});
                statement = QUOTE([ARR_2(this,false)] call FUNC(rearCamera));
            };
        };
        class Components: Components {
            // The gunner's sight as sensors: thermal and day channel, at the sight (sensorPosition
            // "gunnerView", inherited) and looking where the gun points.
            class SensorsManagerComponent {
                class Components {
                    class IRSensorComponent: SensorTemplateIR {
                        class AirTarget {
                            minRange = 500;
                            maxRange = 3000;
                            objectDistanceLimitCoef = -1;
                            viewDistanceLimitCoef = 1;
                        };
                        class GroundTarget {
                            minRange = 500;
                            maxRange = 3000;
                            objectDistanceLimitCoef = 1;
                            viewDistanceLimitCoef = 1;
                        };
                        angleRangeHorizontal = 60;
                        angleRangeVertical = 40;
                        animDirection = "otochlaven";
                    };
                    class VisualSensorComponent: SensorTemplateVisual {
                        class AirTarget {
                            minRange = 500;
                            maxRange = 2000;
                            objectDistanceLimitCoef = -1;
                            viewDistanceLimitCoef = 1;
                        };
                        class GroundTarget {
                            minRange = 500;
                            maxRange = 2000;
                            objectDistanceLimitCoef = 1;
                            viewDistanceLimitCoef = 1;
                        };
                        angleRangeHorizontal = 60;
                        angleRangeVertical = 40;
                        animDirection = "otochlaven";
                    };
                    class DataLinkSensorComponent: SensorTemplateDataLink {};
                };
            };
            KAI_PANELS(Driver);
        };

        class Turrets: Turrets {
            class MainTurret: MainTurret {
                weapons[] = {"t87_autocannon_25mm_kai", "LMG_coax_ext"};
                stabilizedInAxes = 3;
                turretInfoType = "RscOptics_APC_Wheeled_03_gunner";
                class ViewOptics: ViewOptics {
                    visionMode[] = {"Normal", "TI"};
                };
                class OpticsIn: Optics_Gunner_APC_03 {
                    class Wide: Wide {
                        visionMode[] = {"Normal", "NVG", "TI"};
                    };
                    class Medium: Medium {
                        visionMode[] = {"Normal", "NVG", "TI"};
                    };
                    class Narrow: Narrow {
                        visionMode[] = {"Normal", "NVG", "TI"};
                    };
                };
                class Components: Components {
                    KAI_PANELS(Gunner);
                };
                class Turrets: Turrets {
                    class CommanderOptics: CommanderOptics {
                        stabilizedInAxes = 3;
                        turretInfoType = "RscOptics_APC_Wheeled_03_commander";
                        class OpticsIn: Optics_Commander_02 {
                            class Wide: Wide {
                                visionMode[] = {"Normal", "NVG", "TI"};
                            };
                            class Medium: Medium {
                                visionMode[] = {"Normal", "NVG", "TI"};
                            };
                            class Narrow: Narrow {
                                visionMode[] = {"Normal", "NVG", "TI"};
                            };
                        };
                        class Components: Components {
                            KAI_PANELS(Commander);
                        };
                    };
                };
            };
            class ObserverTurret: ObserverTurret {
                class ViewOptics: ViewOptics {
                    visionMode[] = {"Normal", "NVG"};
                };
                class ViewGunner: ViewOptics {};
            };
            class FrontObserverTurret: FrontObserverTurret {
                class ViewOptics: ViewOptics {
                    visionMode[] = {"Normal", "NVG"};
                };
                class ViewGunner: ViewOptics {};
            };
        };

        // The Kai's cannon has fire control; the animations follow whichever cannon is fitted.
        class AnimationSources: AnimationSources {
            class revolving_cannon: revolving_cannon {
                weapon = "t87_autocannon_25mm_kai";
            };
            class recoil_source: recoil_source {
                weapon = "t87_autocannon_25mm_kai";
            };
        };
    };
    class t87_type87_kai_b: t87_type87_kai_base {
        scope = 2;
        scopeCurator = 2;
        side = 1;
        faction = "t87_jgsdf";
        editorPreview = QPATHTOF(data\ui\t87_type87_b.jpg);
    };
};

class CfgWeapons {
    class autocannon_Base_F;
    class autocannon_30mm_CTWS: autocannon_Base_F {
        class HE: autocannon_Base_F {
            class player;
            class close;
            class short;
            class medium;
            class far;
        };
        class AP: autocannon_Base_F {
            class player;
            class close;
            class short;
            class medium;
            class far;
        };
    };
    // Oerlikon KBA 25 mm, built on the vanilla 30 mm (same fire modes). Real version: no fire
    // control (no laser ranging, no lead); ballisticsComputer 2 = manual zeroing, the sight
    // range is set by hand (Page Up/Down, turret discreteDistance).
    // reloadTime 0.1 = the real 600 rds/min; set in every mode, as they inherit the vanilla 0.3.
    class t87_autocannon_25mm: autocannon_30mm_CTWS {
        author = AUTHOR;
        displayName = CSTRING(Autocannon);
        ballisticsComputer = 2;
        FCSMaxLeadSpeed = 0;
        class HE: HE {
            displayName = CSTRING(Autocannon);
            magazines[] = {"t87_150Rnd_25mm_HEI_shells_Tracer_Red"};
            ballisticsComputer = 2;
            FCSMaxLeadSpeed = 0;
            class player: player {
                reloadTime = 0.1;
            };
            class close: close {
                reloadTime = 0.1;
            };
            class short: short {
                reloadTime = 0.1;
            };
            class medium: medium {
                reloadTime = 0.1;
            };
            class far: far {
                reloadTime = 0.1;
            };
        };
        class AP: AP {
            displayName = CSTRING(Autocannon);
            magazines[] = {"t87_50Rnd_25mm_APDS_shells_Tracer_Red"};
            ballisticsComputer = 2;
            FCSMaxLeadSpeed = 0;
            class player: player {
                reloadTime = 0.1;
            };
            class close: close {
                reloadTime = 0.1;
            };
            class short: short {
                reloadTime = 0.1;
            };
            class medium: medium {
                reloadTime = 0.1;
            };
            class far: far {
                reloadTime = 0.1;
            };
        };
    };
    // Kai: the same cannon with the vanilla fire control (laser ranging, automatic zeroing, lead).
    class t87_autocannon_25mm_kai: t87_autocannon_25mm {
        ballisticsComputer = 2 + 16;
        FCSMaxLeadSpeed = 30.5556;
        class HE: HE {
            ballisticsComputer = 2 + 16;
            FCSMaxLeadSpeed = 30.5556;
        };
        class AP: AP {
            ballisticsComputer = 2 + 16;
            FCSMaxLeadSpeed = 30.5556;
        };
    };
};

class CfgMagazines {
    class 140Rnd_30mm_MP_shells_Tracer_Red;
    class 60Rnd_30mm_APFSDS_shells_Tracer_Red;
    class t87_150Rnd_25mm_HEI_shells_Tracer_Red: 140Rnd_30mm_MP_shells_Tracer_Red {
        author = AUTHOR;
        displayName = CSTRING(HEI);
        displayNameShort = "HEI-T";
        displayNameMFDFormat = "HEI-T";
        ammo = "t87_B_25mm_HEI_Tracer_Red";
        initSpeed = 1100;
        count = 150;
    };
    class t87_50Rnd_25mm_APDS_shells_Tracer_Red: 60Rnd_30mm_APFSDS_shells_Tracer_Red {
        author = AUTHOR;
        displayName = CSTRING(APDS);
        displayNameShort = "APDS-T";
        displayNameMFDFormat = "APDS-T";
        ammo = "t87_B_25mm_APDS_Tracer_Red";
        initSpeed = 1335;
        count = 50;
    };
};

class CfgAmmo {
    class B_30mm_HE_Tracer_Red;
    class B_30mm_AP_Tracer_Red;
    // Roughly three quarters of the vanilla 30 mm values; to be tuned in game.
    class t87_B_25mm_HEI_Tracer_Red: B_30mm_HE_Tracer_Red {
        hit = 24;
        indirectHit = 6;
        indirectHitRange = 2.5;
        caliber = 1.1;
        typicalSpeed = 1100;
    };
    class t87_B_25mm_APDS_Tracer_Red: B_30mm_AP_Tracer_Red {
        hit = 65;
        caliber = 3.4;
        typicalSpeed = 1335;
    };
};
