def dump_config_to_json(config: dict) -> dict:
    json_config: dict = {}
    temp_dataset_args: dict = {"general": {}, "datasets": [{"subsets": []}]}
    for key, value in config.items():
        if key == "dataset_args":
            for arg_name, arg_value in value.items():
                if arg_name != "datasets" and arg_name != "user_defined_dataset_args":
                    temp_dataset_args["general"][arg_name] = arg_value
                elif arg_name == "user_defined_dataset_args":
                    for n, v in arg_value.items():
                        temp_dataset_args["general"][n] = v
                else:
                    for subset in arg_value:
                        temp_subset_args: dict = {}
                        for arg, val in subset.items():
                            if arg != "user_defined_dataset_args":
                                temp_subset_args[arg] = val
                                continue
                            for n, v in val.items():
                                temp_subset_args[n] = v
                        temp_dataset_args["datasets"][0]["subsets"].append(
                            temp_subset_args
                        )
            continue
        for arg_name, arg_value in value.items():
            if (
                arg_name == "network_args"
                or arg_name == "optimizer_args"
                or arg_name == "lr_scheduler_args"
            ):
                temp: list[str] = []
                for arg, val in arg_value.items():
                    temp.append(f"{arg}={val}")
                json_config[arg_name] = temp
                continue
            if arg_name == "unet_lr" or arg_name == "text_encoder_lr":
                json_config[arg_name] = float(arg_value)
                continue
            json_config[arg_name] = arg_value
    json_config["dataset_args"] = temp_dataset_args
    return json_config


def dump_anima_config_to_json(config: dict) -> dict:
    json_config: dict = {}
    temp_dataset_args: dict = {"general": {}, "datasets": []}
    for key, value in config.items():
        if key == "dataset_args":
            for arg_name, arg_value in value.items():
                if arg_name != "datasets" and arg_name != "user_defined_dataset_args":
                    temp_dataset_args["general"][arg_name] = arg_value
                elif arg_name == "user_defined_dataset_args":
                    for n, v in arg_value.items():
                        temp_dataset_args["general"][n] = v
                else:
                    for dataset in arg_value:
                        temp_dataset: dict = {}
                        for arg, val in dataset.items():
                            if arg == "subsets":
                                for subset in val:
                                    temp_subset_args: dict = {}
                                    for s_arg, s_val in subset.items():
                                        if s_arg != "user_defined_dataset_args":
                                            temp_subset_args[s_arg] = s_val
                                        else:
                                            for n, v in s_val.items():
                                                temp_subset_args[n] = v
                                    temp_dataset.setdefault("subsets", []).append(
                                        temp_subset_args
                                    )
                            elif arg != "user_defined_dataset_args":
                                temp_dataset[arg] = val
                            else:
                                for n, v in val.items():
                                    temp_dataset[n] = v
                        temp_dataset_args["datasets"].append(temp_dataset)
            continue
        for arg_name, arg_value in value.items():
            if (
                arg_name == "network_args"
                or arg_name == "optimizer_args"
                or arg_name == "lr_scheduler_args"
            ):
                temp: list[str] = []
                for arg, val in arg_value.items():
                    temp.append(f"{arg}={val}")
                json_config[arg_name] = temp
                continue
            if arg_name == "unet_lr" or arg_name == "text_encoder_lr":
                json_config[arg_name] = float(arg_value)
                continue
            json_config[arg_name] = arg_value
    json_config["dataset_args"] = temp_dataset_args
    return json_config
