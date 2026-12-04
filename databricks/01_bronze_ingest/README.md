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