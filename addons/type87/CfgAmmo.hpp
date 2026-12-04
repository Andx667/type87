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
