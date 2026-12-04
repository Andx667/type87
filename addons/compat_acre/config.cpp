#include "script_component.hpp"

class CfgPatches {
    class ADDON {
        name = COMPONENT_NAME;
        author = AUTHOR;
        url = "https://github.com/Andx667/type87";
        requiredVersion = REQUIRED_VERSION;
        requiredAddons[] = {"t87_type87", "acre_sys_rack", "acre_sys_intercom"};
        skipWhenMissingDependencies = 1;
        units[] = {};
        weapons[] = {};
        VERSION_CONFIG;
    };
};

#include "CfgVehicles.hpp"
