import os
import pandas as pd

base_dir = "data_pc_BRCA"
samples_dir = os.path.join(base_dir, "samples")
metadata_path = os.path.join(base_dir, "sample_metadata_BRCA.csv")
outputh_path = os.path.join(base_dir, "BRCA_dataset.csv")

metadata = pd.read_csv(metadata_path)
metadata.columns = ["id", "cohort", "sample_type"]
print(f"Total samples: {len(metadata)}")

sample_ids = metadata["id"].tolist()
sample_dataframes = []

for sid in sample_ids:
    sample_file = os.path.join(samples_dir, f"{sid}.csv")

    df_sample = pd.read_csv(sample_file)
    df_sample.columns = ["Ensembl_ID", sid]
    sample_dataframes.append(df_sample)

merged = sample_dataframes[0]

for df_sample in sample_dataframes[1:]:
    merged = pd.merge(merged, df_sample, on="Ensembl_ID", how="outer")

merged.set_index("Ensembl_ID", inplace=True)
df_brca = merged.transpose().reset_index()
df_brca.rename(columns={"index": "id"}, inplace=True)

df_brca = df_brca.merge(metadata[["id", "sample_type"]], on="id", how="left")

df_brca.to_csv(outputh_path, index=False)

print(f"\n✅ Done")
print(f"Dimensões finais: {df_brca.shape[0]} amostras x {df_brca.shape[1]} colunas")

print("\nExemplo de linhas:")
print(df_brca.head())
