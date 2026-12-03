# compat_ace

ACE3 support for the Type 87 RCV. Loaded only when ACE is (`skipWhenMissingDependencies`).

- External gear: ACE interaction actions (`ace_interaction_anims`) on `t87_type87_base`, so on both versions, to take off each jerry can and the shovel. Each action is named after the animation source that hides the item (`t87_hide_jerrycan_1`, `t87_hide_jerrycan_2`, `t87_hide_shovel`, defined in `t87_type87` and shown in the garage) and appears at the item's memory point (`gear_jerrycan_1_pos`, `gear_jerrycan_2_pos`, `gear_shovel_pos`). ACE `animate`s the model animation of that name to 1 after the progress bar (so the `model.cfg` animation must have the source's name) and hands out `items[]`: the shovel as an `ACE_EntrenchingTool` in the inventory, each jerry can as a `Land_CanisterFuel_F` on the ground, which ACE refuel makes usable fuel cans. There is no action to put the gear back.
