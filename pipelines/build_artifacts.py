"""
Rebuild similarity artifacts (top-50 per game) and write to artifacts/.

Artifact builder (pipelines/build_artifacts.py)
Inputs: current gamedata.parquet
Output: gamedata_v2.0.parquet, similarity_top50_v2.0.parquet, manifest.json (with checksums, versions)


"""
def main():
    print("build_artifacts: stub")

if __name__ == "__main__":
    main()
