# Dataset sample

A small, human-inspectable sample of the annotated dataset used in this project.

| Our id | Class | Sample images |
|---|---|---:|
| 0 | rickshaw | 20 |
| 4 | bus | 20 |
| 5 | motorcycle | 20 |

The full dataset is not committed because the images are ~10 GB. It is fully
reproducible with the commands in the top-level README:

```bash
python -m src.bootstrap_idd --limit 1400 --out idd
python -m src.bootstrap_idd --limit 2000 --splits validation --out idd_val
python -m src.bootstrap_idd --limit 4000 --out idd_more
# DhakaAI: kaggle datasets download -d awsaf49/dhakaai-3-fold-cv-yolo-dataset
python -m src.import_yolo --src <dhakaai> --out dhakaai --mapping configs/mapping_dhakaai.json --require-mapped
python -m src.prepare_dataset --name combined_xl --test-groups-from <idd_manifest> --guard-test-leakage
```

Labels are YOLO format. Only ids 0 (rickshaw), 4 (bus) and 5 (motorcycle)
have instances; the other three ids are unused in the final 3-class system.
