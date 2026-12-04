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
