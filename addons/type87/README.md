# type87

The Type 87 RCV: vehicle config, `model.cfg`, P3D and textures.

- `t87_type87.p3d` is exported from `type87_work.blend` (collection `P3D`) with Arma 3 Object Builder; `data/` holds the textures converted by `tools/convert_textures.py`.
- The `P3D` collection faces Blender −Y, which is the front in Arma (the game sees the model turned 180° from Blender +Y; left is Blender +X). The parts in collection `Type87` still face +Y for the promo renders, so LODs built from them must be rotated 180° about Z before export.
- Gunner and commander use the vanilla `crew_tank01_out`/`crew_tank01_in` poses, which belong to the `crew_tank01` proxies (the Gorgon poses belong to the Gorgon's own proxies and put the head in the wrong place). The proxies sit at z = 1.15 (Blender) because `crew_tank01_out` puts the head about 1.8 m above the proxy, which brings it about 0.45 m above the hatch rims.
- The commander's sight turns on its own bones `com_turret`/`com_gun` (children of `otocvez`, sources `comTurret`/`comGun`). The vanilla `CommanderOptics` default `obsTurret`/`obsGun` would collide with the rear observer.
- Barrel and muzzle brake are the bone `recoil` (child of `otochlaven`); they slide back 8 cm per shot along `recoil_axis` (memory LOD, 1 m long so the offset is in metres), driven by the cannon's `reload` source.
- Everything on the turret front, mantlet side plates included, must be in `otocvez` (and `otochlaven` where it elevates). Parts left in the hull stay behind when the turret turns and cut through the gunner's sight.
- The wheel animations in `model.cfg` are written out in full: Binarize silently drops animations built with `##`/`#` macros.
- The Geometry LOD's vertex masses (15 t) are weighted so the centre of mass sits over the middle of the three axles. All six wheels share one `sprungMass`, and a centre of mass ahead of that point left the front springs bottomed out and the nose down.
- The view masks `t87_optics_driver.p3d` (three periscope blocks) and `t87_optics_observer.p3d` (one large periscope, both observers) are built by `tools/optics/`: `mask_texture.py` draws the mask, `mask_p3d.py` (in Blender with A3OB) builds the plane. The game scales an optics model by its extent (a 16:9 screen shows about 0.267 × 0.207 of the model's half-size, measured in game), so the mask plane is sized against the black frame around it to fill the screen exactly; the frame keeps wider screens closed.
- The driver has no proxy yet; his view is the memory point `driverview` at the front of the driver's hatch (hull front right).
- The vehicle builds on vanilla `Wheeled_APC_F`; the turret, sights and cannon borrow from the Gorgon (`APC_Wheeled_03`) and its 30 mm cannon, with 25 mm ammunition values. The real vehicle's values and where they come from are in `docs/research.md`.
- The front observer is a fixed turret (`FrontObserverTurret`, no bones) looking ahead from the memory point `frontobserverview` at his hatch, hull front left.
- The rear observer is a fixed turret (`ObserverTurret`) looking back through the periscope housing behind the turret (`observerview`, Blender 0.5, 1.28, 2.02, just behind its rear-facing glass). `obs_turret`/`obs_gun` in `model.cfg` are bones with memory points only; `obsTurret` is turned 180° at source value 0, because turning the turret to 180° in config did not turn the view in game.
- Gunner and commander are person turrets (`isPersonTurret`): turned out they use their own weapons and binoculars. Their proxies (vanilla `crew_tank01`) are in the turret selection `otocvez` in LODs 1, 2 and 4.
