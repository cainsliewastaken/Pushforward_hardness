# Node request, coordinator to the owner (2026-11-30, ~13:19)

"OH1v4_MSE is signed (CONSOLIDATED ALL_FOUR_PASS on md5 fa272f21), its code is installed and re-signed at the new bench tree, and the smoke and T6 RUN lines are signed. Request for its runs:
- account m5326 (please confirm), interactive QOS, 1 node x 4 GPUs, 1.5 h;
- plan: the gate and check_repro; T6 (3 arms x 100 steps, about 5 min); the smoke (20 steps); then the 7 arm runs (arms 1 and 2 at seeds 5, 6, 7 and arm 3 at seed 5; 600 steps each at about 3 s/step, about 30 min each) on 4 lanes in 2 rounds, about 1 h;
- if T-c or P6 is signed by then, it uses idle lanes within the same node time;
- released as soon as the signed work is done."
