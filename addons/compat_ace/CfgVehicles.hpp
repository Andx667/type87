class CfgVehicles {
    class Wheeled_APC_F;
    class t87_type87_base: Wheeled_APC_F {
        // Cook-off fire jets come out of these selections; ACE's Wheeled_APC_F default
        // (poklop_gunner, poklop_commander) doesn't exist on this model.
        ace_cookoff_cookoffSelections[] = {"hatch_gunner", "hatch_commander"};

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
    // Hunter-killer: the gunner can watch the commander's sight, the commander can watch and
    // slew the main turret onto their target (ACE default {{{0}, 1}, {{0,0}, 3}}, which matches
    // this turret layout). Kai only: the real 1987 vehicle has no such link.
    class t87_type87_kai_base: t87_type87_base {
        ace_hunterkiller = 1;
    };
};
