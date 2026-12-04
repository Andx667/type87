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
