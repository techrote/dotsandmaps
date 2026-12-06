# Checks that changed the build

1. **Route geometry first.** The Play profile and cave underside are one
   continent, defined by shared hand-picked curves. At the 15 cut points
   the floor profile changes by at most 0.78 cells over one x step. This
   qualifies spatial continuity of the editor source, not streaming or
   live particle continuity between files.
2. **Independent envelope pass.** In an early terrain pass Willow's
   direct shoulder segment approached occupied cells by 5 cells; the
   dive pool approach also came within about 10 cells at one point.
   The final conservative commands climb before those obstacles. See
   the linear-sampling audit and actual flight traces. The line audit
   is not a pilot simulator.
3. **Integrated material inspection.** A straight slate-to-chalk color
   join inside a solid roof read like a split tile. Its replacement is
   a slanted, irregular mineral contact, preserving the physical roof
   aperture. The artwork uses native materials so exact colors and
   textures differ naturally from a material-code atlas.
4. **Native visual polish.** First engine captures showed actively
   falling rectangular starting deposits. The final layouts embed initial
   liquids in hollows and drape sand against real slopes, so the landscape
   looks geological before pressing Play, not only once the simulation
   settles. Sea water occupies a continuous piece of the source before
   the workbench save cut. Its simulation does not cross save files.
5. **Material names are not shader swatches.** The first cave render showed
   that an attractive material-code purple actually rendered as patterned
   stained glass. Changed those facets to mineral rock salt and reduced
   fixed rear scattering inside the caves. This changes appearance only;
   the Play material hash, spawn and route coordinates stay identical.
6. **Presentation.** Open sky is empty native space rather than one
   enormous tiled material. Document optics use fixed focus; all camera
   parallax gains and all rear time-varying behavior are disabled.
