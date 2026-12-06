# Field test quality checks

The first native scripted course attempted to bank upward and east with
the old clearance. It clipped the west grove. The shipped terrain retains
the mature trees; the corrected course instead gains altitude in the
opening meadow, crosses above both groves, descends to view the backwater,
and climbs again before the east crown. All 16 corrected gates passed
using ordinary stock Arcadelander input on the exact save.

The separately restarted native graphical test advanced 256 actual
simulation ticks and reread Play material cells. Water lay between the
two real banks at the start and remained there; the crest moved from
y783 to y782, zero water cells were found outside the authored bank
columns, and neither snapshot contained wood in those columns. This
checks the default state, not every outcome after a player digs a bank.

A fresh launcher check used the save extracted from the distributed ZIP,
confirmed its exact hash and Play-only startup in matching Linux
Workbench. The Windows BAT itself remains untested.

This is one complete 2,048 × 1,024 field-test slice, not an assertion
that the previous Foldlands sectors have already been replaced.
