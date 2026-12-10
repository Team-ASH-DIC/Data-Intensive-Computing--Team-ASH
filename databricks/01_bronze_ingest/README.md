# Bronze Ingestion

## Purpose

Load original NASA HDF5 rainfall files into a Delta table for further processing.

## Implementation

We used h5py to read the precipitation, latitude and longitude arrays. The data was filtered using the geographical bounding box selected in Phase 2 and converted into a Spark DataFrame.

## Input

NASA HDF5 files stored in:

/Volumes/workspace/team_ash/raw_data/

## Output

workspace.team_ash.bronze_rainfall_sample

## Results

Two HDF5 files were processed successfully, producing 153,400 records per file and 306,800 records in total.

## Limitations

The current implementation processes two files. Batch-wise ingestion is required for the complete dataset. The geographical bounding box also includes some non-US locations.

## Reproduction

Run the environment setup notebook, upload the NASA files to the raw data volume and execute the Bronze notebook in order.

## Full-Scale Bronze Ingestion

After testing the initial pipeline with two HDF5 files, we extended the implementation to process the entire available NASA GPM IMERG dataset in Databricks.

### Input and Output

- Input volume: `/Volumes/workspace/team_ash/raw_data/`
- Source format: NASA GPM IMERG Final Run V07 HDF5
- Notebook: `01_bronze_full_scale`
- Output Delta table: `workspace.team_ash.bronze_rainfall_full`
- Geographical bounds: 24°N–50°N and 125°W–66°W

### Implementation

Reading the entire dataset into memory was not practical because of its size. We optimized the HDF5 reader to extract only the required geographical region instead of loading the entire global precipitation grid.

The files were processed in batches of 10 and appended to a Delta table. Before each execution, the pipeline checked which source files had already been processed and selected only the remaining files. This allowed us to resume ingestion without processing the same files again.

### Final Execution Results

| Metric | Result |
|---|---:|
| Available HDF5 files | 2,066 |
| Total Bronze records | 316,924,400 |
| Records per file | 153,400 |
| Unique observation intervals | 2,066 |
| Invalid record-count files | 0 |
| Invalid interval files | 0 |
| Null timestamps | 0 |
| Complete observation days | 43 |
| Available files processed | 100% |

The final dataset is approximately 1,033 times larger than our initial two-file prototype.

### Performance Evaluation

| Execution | Files | Records | Time (seconds) |
|---|---:|---:|---:|
| Initial benchmark | 10 | 1,534,000 | 19.11 |
| Extended benchmark | 200 | 30,680,000 | 268.68 |
| Successful recovery run | 500 | 76,700,000 | 674.40 |
| Final ingestion run | 424 | 65,041,600 | 518.23 |

Processing more files per execution while maintaining the same batch size helped reduce repeated execution overhead.

### Challenges and Recovery

During large-scale ingestion, a Spark Connect session expired before the selected files could be completely processed. Previously committed batches remained available in the Delta table.

After reconnecting, the pipeline identified the files that were already ingested and continued with the remaining files. The final record count and file-level validation confirmed that all 2,066 available files were processed successfully.

### Data Coverage and Limitations

The intended study period was August 1 to September 14, 2025, containing 2,160 half-hourly intervals. The available dataset contained 2,066 intervals, leaving 94 missing intervals.

August 1 was unavailable, and August 2 contained only two observations. Complete daily coverage was available from August 3 to September 14. One file from the original 2,067-file collection was unavailable during full-scale ingestion.

The geographical bounding box also includes some locations outside the contiguous United States. This limitation must be considered when interpreting geographical results.

### Reproducibility

1. Upload the HDF5 files to the raw data volume.
2. Install the required dependencies.
3. Execute the configuration and inventory validation cells.
4. Run the optimized HDF5 reader and verify its output.
5. Execute the batch ingestion cell until no pending files remain.
6. Run the aggregate and file-level integrity validation cells.

The pipeline uses append operations and checks previously committed source files before resuming. Only one ingestion writer should operate at a time. The original prototype tables remain unchanged.

The validated Bronze table serves as the input for the full-scale Silver cleaning stage.