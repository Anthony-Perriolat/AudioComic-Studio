# Timeline JSON schema

DeepSeek must return a JSON array of blocks. Three block types are supported.

## `dialogue`

```json
{
  "type": "dialogue",
  "personnage": "nom_du_clone_vocal",
  "texte": "La réplique exacte à dire",
  "emotion": "peur",
  "vitesse": 1.1
}
```

| field      | type    | notes                                       |
|------------|---------|---------------------------------------------|
| personnage | string  | must match a voice id from `/api/ingest/voices` |
| texte      | string  | spoken line                                 |
| emotion    | string  | `neutre`, `joie`, `peur`, `colere`, ...     |
| vitesse    | float   | speech-rate multiplier, 0.5 – 2.0           |

## `bruitage`

```json
{ "type": "bruitage", "effet": "explosion_lointaine", "volume": 0.6 }
```

## `musique`

```json
{ "type": "musique", "ambiance": "tension", "volume": 0.4 }
```

Blocks play strictly in array order. Overlap/timing rules will be handled
by the mixer based on clip durations.
