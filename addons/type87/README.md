# type87

The Type 87 RCV: vehicle config, `model.cfg`, P3D and textures.

- `t87_type87.p3d` is exported from `type87_work.blend` (collection `P3D`) with Arma 3 Object Builder; `data/` holds the textures converted by `tools/convert_textures.py`.
- The vehicle builds on vanilla `Wheeled_APC_F`; the turret, sights and cannon borrow from the Gorgon (`APC_Wheeled_03`) and its 30 mm cannon, with 25 mm ammunition values. The real vehicle's values and where they come from are in `docs/research.md`.
- The rear observer is a turret, not a cargo seat, so he can look rearwards: `obs_turret`/`obs_gun` in `model.cfg` are bones with memory points only.
- Gunner and commander are person turrets (`isPersonTurret`): turned out they use their own weapons and binoculars. Their proxies (vanilla `crew_tank01`) are in the turret selection `otocvez` in LODs 1, 2 and 4.
