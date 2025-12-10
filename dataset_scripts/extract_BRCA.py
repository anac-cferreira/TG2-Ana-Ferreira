import os
import shutil
import pandas as pd

base_dir = "data_pc/generalization_pc/data/tcga_cohorts_and_tumor_classification/samples/TCGA"
metadata_path = "data_pc/generalization_pc/data/tcga_cohorts_and_tumor_classification/sample_metadata.csv"
output_dir = "data_pc_BRCA"
output_samples_dir = os.path.join(output_dir, "samples")

metadata = pd.read_csv(metadata_path)
metadata = metadata.rename(columns={metadata.columns[0]: "id"}) 
print(f"Total samples: {len(metadata)}")

brca_samples = metadata[metadata["cohort"].str.upper() == "BRCA"]
print(f"BRCA samples: {len(brca_samples)}")

os.makedirs(output_samples_dir, exist_ok=True)

for sample_id in brca_samples["id"]:
    split_sample = sample_id.split('-')
    subdir1, subdir2 = split_sample[1], split_sample[2]
    src_path = os.path.join(base_dir, subdir1, subdir2, f"{sample_id}.csv")
    dst_path = os.path.join(output_samples_dir, f"{sample_id}.csv")
    
    if os.path.exists(src_path):
        shutil.copy2(src_path, dst_path)
    else:
        print(f"[WARN] .csv not found: {src_path}")

filtered_metadata_path = os.path.join(output_dir, "sample_metadata_BRCA.csv")
brca_samples.to_csv(filtered_metadata_path, index=False)

print("\n✅ Done!")
