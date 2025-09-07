A set of java servlets along with a java backend for matching protein secondary structural element (SSE) patterns to 3D protein structure instances. The underlying model is the TOPS (Topology Of Protein Structures) which is a Eulerian graph of SSEs connected by edges representing either hydrogen bond ladders or chirality relationships.

---

## Python Conversion

This repository contains a partial conversion of the original Java codebase to Python. The core backend pipeline, a command-line interface, and a simple web API have been converted.

### How to Run the Python Code

There are three main ways to run the code: through the Command-Line Interface (CLI), as a Web API, or by running the test suite.

#### 1. First-Time Setup

Before running anything, you need to install the necessary Python dependencies. From the root directory of the repository, run:

```bash
pip install -r requirements.txt
```

#### 2. Running the Command-Line Interface (CLI)

This is the best way to test the end-to-end backend pipeline. The script takes a TOPS pattern string and a PDB file as input.

**To run the CLI, use the following command structure:**

```bash
export PYTHONPATH=./py_src
python -m tops.cli.main --pattern "<your_pattern>" --input <path_to_pdb_file>
```

**Example:**
This example uses a test pattern and one of the PDB files included in the repository.

```bash
export PYTHONPATH=./py_src
python -m tops.cli.main --pattern "test_pat HE" --input src/test/resources/examples/pdb/1aba.pdb
```

**Note:** The conversion of the full secondary structure detection logic is not yet complete. The CLI currently uses a simplified conversion to generate the target TOPS string, so matching will only work for very simple patterns.

#### 3. Running the Web API

A simple Flask-based API is available.

**1. Start the server:**
Run the following command from the root directory.

```bash
export PYTHONPATH=./py_src
python -m tops.web.app
```

You should see output indicating that the server is running, usually on `http://127.0.0.1:5000/`.

**2. Send a request:**
Open another terminal and use `curl` (or a web browser) to send a request to the `/match` endpoint. You need to provide `pattern` and `target` TOPS strings as query parameters.

**Example:**

```bash
curl "http://127.0.0.1:5000/match?pattern=test%20E&target=target%20NEEC"
```

**Expected JSON Response:**

```json
{
  "correspondence": [
    0
  ],
  "match_found": true
}
```

#### 4. Running the Tests

An integration test is included that verifies the data processing pipeline.

**To run the test, use the following command from the root directory:**

```bash
export PYTHONPATH=./py_src
python -m pytest py_src/tops/test_pipeline.py
```

You should see a confirmation that 1 test passed.
