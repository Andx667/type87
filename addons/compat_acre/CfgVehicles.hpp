class CfgVehicles {
    class Car_F;
    class Wheeled_APC_F: Car_F {
        class AcreRacks {
            class Rack_1;
        };
    };
    class t87_type87_base: Wheeled_APC_F {
        // The crew intercom (all four crew seats, commander as master) comes from ACRE's
        // Wheeled_APC_F unchanged. The real vehicle has antennas on both turret sides, so two
        // racks. "crew" includes both observers (non-FFV turrets): the front observer is the
        // real radio operator.
        class AcreRacks: AcreRacks {
            // ACRE's PRC-117F rack, opened to the whole crew (ACRE: driver, commander, gunner).
            class Rack_1: Rack_1 {
                allowedPositions[] = {"crew"};
            };
            // A second PRC-117F, same rack and access.
            class Rack_2: Rack_1 {
                displayName = CSTRING(Rack2);
                shortName = CSTRING(Rack2Short);
            };
        };

        // Infantry phone at the rear left, for infantry to talk to the crew. Model coordinates,
        // measured in game (Arma recentres the model, Blender values don't fit).
        acre_hasInfantryPhone = 1;
        acre_infantryPhonePosition[] = {-0.850342, -2.56228, -0.858411};
    };
};
