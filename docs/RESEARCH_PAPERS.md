# Research papers followed

Full-text PDFs are in `docs/papers/`. Only these four papers directly shaped the
method or the evaluation protocol used in this repository.

| # | Paper | Why it is here | PDF |
|---|---|---|---|
| 1 | Redmon, Divvala, Girshick, Farhadi. *You Only Look Once: Unified, Real-Time Object Detection.* CVPR 2016. arXiv:1506.02640 | The detector family the project builds on. | `docs/papers/Redmon_2016_YOLO.pdf` |
| 2 | Varma, Subramanian, Namboodiri, Chandraker, Jawahar. *IDD: A Dataset for Exploring Problems of Autonomous Navigation in Unconstrained Environments.* WACV 2019. arXiv:1811.10200 | Source of the Indian street scenes and the `autorickshaw` class that became our `rickshaw`. | `docs/papers/Varma_2019_IDD.pdf` |
| 3 | Lin et al. *Microsoft COCO: Common Objects in Context.* ECCV 2014. arXiv:1405.0312 | The pretrained label space we compare against, and the AP definition (101-point interpolation, IoU 0.50:0.95). | `docs/papers/Lin_2014_COCO.pdf` |
| 4 | Solovyev, Wang, Gabruseva. *Weighted Boxes Fusion: Ensembling boxes for different object detection models.* arXiv:1910.13302 | The ensemble variant in `src/ensemble.py`. | `docs/papers/Solovyev_2021_WBF.pdf` |

Additional references cited in the report but not distributed as PDFs (framework
documentation and the DhakaAI challenge):

- Jocher, G. et al. *Ultralytics YOLO11.* 2024. <https://docs.ultralytics.com>
- *Dhaka AI Traffic Detection Challenge*, 2020. Kaggle dataset `rifat963/dhakaai-dhaka-based-traffic-detection-dataset`.
- Efron, B. *Bootstrap Methods: Another Look at the Jackknife.* Annals of Statistics, 1979.
- Everingham, M. et al. *The PASCAL Visual Object Classes Challenge.* IJCV 2010.

## How each paper is actually used

- **YOLO (1):** architecture family and the single-stage detection idea. The trained
  checkpoints are Ultralytics YOLO11/YOLO26 weights, not the original 2016 network.
- **IDD (2):** 3,386 base images plus 2,000 validation-pool images, remapped from
  IDD's `autorickshaw`, `bus` and `motorcycle` ids to our three ids. IDD's other
  classes are not used.
- **COCO (3):** defines the baseline model's label space and the AP computation. Our
  evaluator in `src/metrics.py` follows the COCO matching rule (greedy, one match per
  ground-truth box, 101-point interpolated AP).
- **WBF (4):** re-implemented in `src/ensemble.py` for the four-model fusion variant
  reported as a secondary result (0.752 mAP@0.5, not statistically separated from the
  single model).
