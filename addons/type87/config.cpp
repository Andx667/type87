class CfgPatches {
    class t87_type87 {
        name = "Type 87 RCV";
        author = "Andx";
        url = "";
        requiredVersion = 2.18;
        requiredAddons[] = {"A3_Armor_F_Gamma_APC_Wheeled_03", "A3_Weapons_F"};
        units[] = {"t87_type87_b"};
        weapons[] = {"t87_autocannon_25mm"};
    };
};

class CfgFactionClasses {
    class t87_jgsdf {
        displayName = "JGSDF";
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

class CfgVehicles {
    class Car_F;
    class Wheeled_APC_F: Car_F {
        class NewTurret;
        class Turrets {
            class MainTurret: NewTurret {
                class Turrets {
                    class CommanderOptics;
                };
            };
        };
        class AnimationSources;
    };

    class t87_type87_base: Wheeled_APC_F {
        author = "Andx";
        displayName = "Type 87 RCV";
        model = "\z\t87\addons\type87\t87_type87.p3d";
        picture = "\A3\armor_f_gamma\APC_Wheeled_03\data\UI\APC_Wheeled_03_ca.paa";
        icon = "\A3\armor_f_gamma\APC_Wheeled_03\Data\UI\map_APC_Wheeled_03_CA.paa";
        editorSubcategory = "EdSubcat_APCs";
        mapSize = 6.5;
        accuracy = 0.25;

        crew = "B_crew_F";
        typicalCargo[] = {"B_Soldier_F"};
        transportSoldier = 2;
        hideWeaponsCargo = 1;
        cargoAction[] = {"passenger_apc_narrow_generic03", "passenger_apc_narrow_generic01"};
        getInAction = "GetInHigh";
        getOutAction = "GetOutHigh";
        cargoGetInAction[] = {"GetInAMV_cargo"};
        cargoGetOutAction[] = {"GetOutLow"};
        memoryPointsGetInDriver = "pos driver";
        memoryPointsGetInDriverDir = "pos driver dir";
        memoryPointsGetInCargo = "pos cargo";
        memoryPointsGetInCargoDir = "pos cargo dir";

        // No crew proxies or view LODs yet: crew stays hidden and looks through optics.
        driverAction = "Driver_APC_Wheeled_03_cannon_F_out";
        driverInAction = "Driver_APC_Wheeled_03_cannon_F_in";
        forceHideDriver = 1;
        driverForceOptics = 1;
        memoryPointDriverOptics = "driverview";
        driverOpticsModel = "\A3\weapons_f\reticle\optics_empty";

        // Type 87: about 15 t, 305 hp diesel, 100 km/h, not amphibious.
        maxSpeed = 100;
        fuelCapacity = 24;
        canFloat = 0;
        simulation = "carx";
        enginePower = 225;
        peakTorque = 1230;
        maxOmega = 220;
        minOmega = 40;
        idleRpm = 400;
        redRpm = 2100;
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
        };        changeGearMinEffectivity[] = {0.5, 0.15, 0.97, 0.97, 0.97, 0.97, 0.985};
        class complexGearbox {
            GearboxRatios[] = {"R1", -4.84, "N", 0, "D1", 3.43, "D2", 2.01, "D3", 1.42, "D4", 1, "D5", 0.75};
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
                maxBrakeTorque = 35000;
                maxHandBrakeTorque = 0;
                suspForceAppPointOffset = "wheel_1_1_center";
                tireForceAppPointOffset = "wheel_1_1_center";
                maxCompression = 0.1;
                maxDroop = 0.15;
                sprungMass = 2500;
                springStrength = 89000;
                springDamperRate = 22600;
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

        // Overall values only; per-component armour comes with the Hit-points LOD.
        armor = 300;
        armorStructural = 4;

        smokeLauncherGrenadeCount = 6;
        smokeLauncherVelocity = 14;
        smokeLauncherOnTurret = 1;
        smokeLauncherAngle = 120;

        class Turrets: Turrets {
            class MainTurret: MainTurret {
                body = "mainTurret";
                gun = "mainGun";
                animationSourceHatch = "hatchGunner";
                weapons[] = {"t87_autocannon_25mm", "LMG_coax_ext"};
                magazines[] = {
                    "t87_150Rnd_25mm_HEI_shells_Tracer_Red",
                    "t87_150Rnd_25mm_HEI_shells_Tracer_Red",
                    "t87_50Rnd_25mm_APDS_shells_Tracer_Red",
                    "t87_50Rnd_25mm_APDS_shells_Tracer_Red",
                    "200Rnd_762x51_Belt_Red",
                    "200Rnd_762x51_Belt_Red",
                    "200Rnd_762x51_Belt_Red",
                    "200Rnd_762x51_Belt_Red",
                    "200Rnd_762x51_Belt_Red"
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
                stabilizedInAxes = 3;
                commanding = 1;
                gunnerAction = "apcwheeled3_slot1_out";
                gunnerInAction = "Gunner_APC_Wheeled_03_cannon_F_in";
                gunnerGetInAction = "GetInAMV_cargo";
                gunnerGetOutAction = "GetOutLow";
                memoryPointsGetInGunner = "pos gunner";
                memoryPointsGetInGunnerDir = "pos gunner dir";
                forceHideGunner = 1;
                gunnerForceOptics = 1;
                inGunnerMayFire = 1;
                outGunnerMayFire = 0;
                memoryPointGunnerOptics = "gunnerview";
                gunnerOpticsModel = "\A3\weapons_f\reticle\Optics_Gunner_02_F";
                turretInfoType = "RscOptics_APC_Wheeled_03_gunner";
                discreteDistance[] = {100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700, 1800, 1900, 2000};
                discreteDistanceInitIndex = 2;
                soundServo[] = {"A3\Sounds_F\vehicles\armor\APC\noises\servo_APC_gunner.wss", 0.39810717, 1, 30};
                soundServoVertical[] = {"A3\Sounds_F\vehicles\armor\APC\noises\servo_APC_gunner_vertical.wss", 0.39810717, 1, 30};
                class ViewOptics: RCWSOptics {
                    visionMode[] = {"Normal", "TI"};
                };
                class OpticsIn: Optics_Gunner_APC_03 {
                    class Wide: Wide {};
                    class Medium: Medium {};
                    class Narrow: Narrow {};
                };
                class Turrets: Turrets {
                    class CommanderOptics: CommanderOptics {
                        animationSourceHatch = "hatchCommander";
                        memoryPointGunnerOptics = "commanderview";
                        memoryPointGunnerOutOptics = "commanderview";
                        memoryPointsGetInGunner = "pos commander";
                        memoryPointsGetInGunnerDir = "pos commander dir";
                        forceHideGunner = 1;
                        gunnerForceOptics = 1;
                        gunnerAction = "Commander_APC_Wheeled_03_cannon_F_out";
                        gunnerInAction = "Commander_APC_Wheeled_03_cannon_F_in";
                        gunnerGetInAction = "GetInAMV_cargo";
                        gunnerGetOutAction = "GetOutLow";
                        gunnerOpticsModel = "\A3\weapons_f\reticle\Optics_Commander_02_F";
                        turretInfoType = "RscOptics_APC_Wheeled_03_commander";
                        weapons[] = {"SmokeLauncher"};
                        magazines[] = {"SmokeLauncherMag"};
                        minElev = -25;
                        maxElev = 60;
                        minTurn = -360;
                        maxTurn = 360;
                        stabilizedInAxes = 3;
                        class OpticsIn: Optics_Commander_02 {
                            class Wide: Wide {};
                            class Medium: Medium {};
                            class Narrow: Narrow {};
                        };
                    };
                };
            };
        };

        class AnimationSources: AnimationSources {
            class revolving_cannon {
                source = "revolving";
                weapon = "t87_autocannon_25mm";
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
        textureList[] = {};
    };

    class t87_type87_b: t87_type87_base {
        scope = 2;
        scopeCurator = 2;
        side = 1;
        faction = "t87_jgsdf";
    };
};

class CfgWeapons {
    class autocannon_Base_F;
    class autocannon_30mm_CTWS: autocannon_Base_F {
        class HE;
        class AP;
    };
    // Oerlikon KBA 25 mm, built on the vanilla 30 mm (same fire modes and rate of fire).
    class t87_autocannon_25mm: autocannon_30mm_CTWS {
        author = "Andx";
        displayName = "Oerlikon KBA 25 mm";
        class HE: HE {
            displayName = "Oerlikon KBA 25 mm";
            magazines[] = {"t87_150Rnd_25mm_HEI_shells_Tracer_Red"};
        };
        class AP: AP {
            displayName = "Oerlikon KBA 25 mm";
            magazines[] = {"t87_50Rnd_25mm_APDS_shells_Tracer_Red"};
        };
    };
};

class CfgMagazines {
    class 140Rnd_30mm_MP_shells_Tracer_Red;
    class 60Rnd_30mm_APFSDS_shells_Tracer_Red;
    class t87_150Rnd_25mm_HEI_shells_Tracer_Red: 140Rnd_30mm_MP_shells_Tracer_Red {
        author = "Andx";
        displayName = "25 mm HEI-T";
        displayNameShort = "HEI-T";
        displayNameMFDFormat = "HEI-T";
        ammo = "t87_B_25mm_HEI_Tracer_Red";
        initSpeed = 1100;
        count = 150;
    };
    class t87_50Rnd_25mm_APDS_shells_Tracer_Red: 60Rnd_30mm_APFSDS_shells_Tracer_Red {
        author = "Andx";
        displayName = "25 mm APDS-T";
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
