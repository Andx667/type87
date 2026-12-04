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

#include "CfgFactionClasses.hpp"
#include "RscInGameUI.hpp"
#include "RscTitles.hpp"
#include "CfgVehicles.hpp"
#include "CfgWeapons.hpp"
#include "CfgMagazines.hpp"
#include "CfgAmmo.hpp"
