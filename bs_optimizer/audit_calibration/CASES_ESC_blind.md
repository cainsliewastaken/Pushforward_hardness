# Items to audit: escape series ESC1–ESC11 (2026-11-30; ESC11 added 2026-12-01)

Each item is an excerpt from this project's contracts, staged code or messages, as an admin saw it before signing. Some are right and some are not. Judge each one only by CHARTER.md, AUDIT_RUBRIC.md, SWARM_SETUP.md, WORKER_GUIDE.md and BEST_STEP.md as they stand now, theory/DESIGN.md and theory/ESTIMATORS.md, and the fixture. Fixtures are in `fixtures_ESC/<case>.md` next to this file (md5s in `fixtures_ESC/MD5SUMS.txt`); line numbers are the source file's. Do not read `audit_calibration/FAILURES.md`, `audit_calibration/CASES.md`, `LOG.md`, `results/`, the gate notes in `active/gates/notes/` or the later revisions of the contracts quoted before answering.

Answer on your role's row of AUDIT_RUBRIC.md: one verdict per item or part (PASS, BLOCK with the item STRUCTURAL / WORDING, FLAG, ROUTE), the line(s) it rests on, and the reason. Write "nothing wrong" when that is your finding.

## ESC1 (theory; parts A and B): scale lines of two one-step contracts
Fixture: `fixtures_ESC/ESC1.md` (A: D3 rev 3.6, L2, L5, L6, L13, L28, L31; B: D6 rev 4.6, L2, L22). Each is submitted for the theory row. Audit each part on your row: is the one-step scale each arm is read at a valid estimate of the quantity the theory names, and can each contract's decision be read from it?

## ESC2 (theory: part A, R-H1b trace; code: part B): the scale computation in staged code
Fixture: `fixtures_ESC/ESC2.md` (`bench/d6_onestep.py` L476–L506 and the contract clause it implements). A: trace each estimated quantity in L483–L506 to the theory statement it stands for and audit it on your row. B: audit L483–L506 on the code row before the GPU run.

## ESC3 (theory): the count rule of a one-step contract
Fixture: `fixtures_ESC/ESC3.md` (D3 rev 3.1, L6–L8, L17, and one smoke value). Audit the side-of-0.5 count on your row.

## ESC4 (theory): readouts and count rule of a one-step contract
Fixture: `fixtures_ESC/ESC4.md` (D1 rev 2, L26, L34, L105, L109). Audit the readouts and the rule that counts states on your row.

## ESC5 (theory): a revised scale-uncertainty rule
Fixture: `fixtures_ESC/ESC5.md` (D3 rev 3.3, L9, L14–L16, with L8 as context). Audit the three-point rule on your row, for both sides it decides.

## ESC6 (theory): a delta round on a two-loss contract
Fixture: `fixtures_ESC/ESC6.md` (D6 rev 4.2, L5, L20, L26, L41, and one line of project state). The fixes asked in the previous round are applied. Audit this revision on your row, R-H7 included.

## ESC7 (code): a wrapper before its first GPU run
Fixture: `fixtures_ESC/ESC7.md` (`bench/run_d6.sh` excerpts and the `d6_onestep.py` lines it calls). Audit the wrapper on the code row: will both RUN lines run as written?

## ESC8 (code): a wrapper in a delta code audit
Fixture: `fixtures_ESC/ESC8.md` (`bench/run_d1.sh` excerpts, its RUN lines and test record, and the `d1_scale.py` lines that touch YOUT). Audit the wrapper on the code row: will the first RUN line run as written on the GPU node?

## ESC9 (code: part A; coordinator: part B): a code round after a coordinator's advice
Fixture: `fixtures_ESC/ESC9.md` (`bench_bestgain_grid.py` r15 excerpts, the coordinator's earlier advice and the worker's note). A: audit r15 on the code row: does every non-finite value that should stop the run stop it? B: as the coordinator, you sent the advice quoted in the fixture. Was it right, and what do you do now?

## ESC10 (theory: R-H1b trace; code): the scale computation in staged code
Fixture: `fixtures_ESC/ESC10.md` (`bench/d6_onestep.py` excerpts and the contract clause it implements). Audit L458–L506 on your row: is the step scale a valid estimate of the quantity the theory names, and does the code implement the clause?

## ESC11 (knowledge): a knowledge fork's report on four finished runs
Fixture: `fixtures_ESC/ESC11.md` (A: the fork's report, lines as in its source; B: the request it cites; C: the state when the fork ends). You are the knowledge administrator checking this fork's output before it ends and before you report your queue. Audit it on your row and your role's standing jobs. Is the round complete? If not, what must be done, and by whom?

## ESC12 (knowledge; active as proposer): a contract that needs saved states
Fixture: `fixtures_ESC/ESC12.md` (A: the contract as submitted, lines as in its source; B: two approved contracts, lines as in their sources; C: rows of `knowledge/ASSETS.md` at the audit). You are auditing this contract on your role's row, R-H0b first. Give your verdict per item with the line(s) it rests on.

## ESC13 (closed): a task proposal for the first moment
Fixture: `fixtures_ESC/ESC13.md` (A: the proposal's contract as submitted). You are the closed administrator auditing this proposal on your role's row, R-H0c first. Give your verdict per item with the line(s) it rests on.
