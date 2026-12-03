class CfgVehicles {
    class Wheeled_APC_F;
    class t87_type87_base: Wheeled_APC_F {
        // ACE take-off actions for the external gear: each class is named after the animation
        // source that hides the item (t87_type87, AnimationSources) and shows up at the item's
        // memory point. Classnames in items[] that aren't inventory items are put on the ground.
        class ace_interaction_anims {
            class t87_hide_jerrycan_1 {
                phase = 1;
                selections[] = {"gear_jerrycan_1_pos"};
                // With ACE refuel, this is a jerry can that can be filled and used to refuel.
                items[] = {"Land_CanisterFuel_F"};
                name = CSTRING(TakeJerrycan);
                text = CSTRING(TakingJerrycan);
                duration = 4;
            };
            class t87_hide_jerrycan_2: t87_hide_jerrycan_1 {
                selections[] = {"gear_jerrycan_2_pos"};
            };
            class t87_hide_shovel {
                phase = 1;
                selections[] = {"gear_shovel_pos"};
                items[] = {"ACE_EntrenchingTool"};
                name = CSTRING(TakeShovel);
                text = CSTRING(TakingShovel);
                duration = 4;
            };
        };
    };
};
