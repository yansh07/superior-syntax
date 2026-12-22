import copy
cfg = {"limits": [10, 20], "meta": {"env": "prod"}}
shallow_cfg = cfg.copy()
deep_cfg = copy.deepcopy(cfg)

cfg["limits"].append(30)
cfg["meta"]["env"] = "staging"

print(shallow_cfg)
print(deep_cfg)