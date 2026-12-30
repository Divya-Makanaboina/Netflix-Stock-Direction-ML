# Original course notebooks

The original linked notebooks were reviewed in Colab but not successfully downloaded as files. This package intentionally does not include them or their unsafe share links.

If you have permission to publish the original team code:
1. Export each notebook from Colab: File > Download > Download .ipynb.
2. Remove the hard-coded Databento credential from Project 1; revoke and rotate the exposed key in the provider account. Use an environment variable or Colab Secrets instead.
3. Clear saved outputs (including data excerpts), remove any sensitive metadata and check the notebook JSON for secrets before committing.
4. Name the files 01_data_preparation.ipynb and 02_classification.ipynb.
5. Reconcile the dataset filenames/versions. Fix the SVM runtime and execute all cells from scratch using authorized data before reporting new results.
6. Confirm collaborator permission, attribution, course policy and data rights.

The separate src/pipeline.py is a later, safer reference adaptation; it is not an original classroom notebook, and its results must be labeled separately.
