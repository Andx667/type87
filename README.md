# Type 87 RCV

Arma 3 mod adding the JGSDF Type 87 reconnaissance combat vehicle (6x6, 25 mm autocannon) to BLUFOR.

## Credits

- 3D model: "Type 87 ARV" by Mikhail_Zelenov, <https://sketchfab.com/3d-models/c99364afb13d4e3d8f4fb83c66dd8c12>, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: split into animated parts, reduced polygon count, added Arma LODs, converted textures.

## Layout

- `addons/type87/`: vehicle config, `model.cfg`, P3D and textures (`data/`).
- `source/`: original and converted textures (not packed).
- `tools/convert_textures.py`: glTF PBR textures to Arma `_co`, `_nohq`, `_smdi`, `_as`.
- `type87_work.blend`: Blender source. Collection `Type87` holds the separated parts, collection `P3D` the LODs exported with Arma 3 Object Builder.

## Build

```
hemtt build
```
