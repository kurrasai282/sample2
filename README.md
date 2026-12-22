# Python Package + FastAPI Microservices

This project demonstrates:
- A reusable `calculator` Python package.
- Five independent FastAPI backend applications.
- Separate virtual environments (one per backend app).
- Inter-service HTTP calls using the `requests` library.

## Requirements
- Python 3.10+
- VS Code (optional)
- Internet access for installing dependencies

## Project structure

```text
python_fastapi_microservices/
├── calculator/
│   ├── __init__.py
│   ├── addition.py
│   ├── subtraction.py
│   ├── multiplication.py
│   └── division.py
├── be_app1/
│   ├── main.py
│   └── requirements.txt
├── be_app2/
│   ├── main.py
│   └── requirements.txt
├── be_app3/
│   ├── main.py
│   └── requirements.txt
├── be_app4/
│   ├── main.py
│   └── requirements.txt
├── be_app5/
│   ├── main.py
│   └── requirements.txt
└── run_all_windows.bat
```

## 1. Create virtual environments

Open a terminal in this project folder and run:

```powershell
cd be_app1
py -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
deactivate
cd ..

cd be_app2
py -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
deactivate
cd ..

cd be_app3
py -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
deactivate
cd ..

cd be_app4
py -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
deactivate
cd ..

cd be_app5
py -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
deactivate
cd ..
```

## 2. Start the five services

Open five separate VS Code terminals. In each terminal:

```powershell
cd be_app1
.\venv\Scripts\activate
uvicorn main:app --reload --port 8001
```

Use the corresponding folder and port for the other services:

| App | Folder | Port | URL |
|---|---|---:|---|
| BE App 1 | `be_app1` | 8001 | http://127.0.0.1:8001/docs |
| BE App 2 | `be_app2` | 8002 | http://127.0.0.1:8002/docs |
| BE App 3 | `be_app3` | 8003 | http://127.0.0.1:8003/docs |
| BE App 4 | `be_app4` | 8004 | http://127.0.0.1:8004/docs |
| BE App 5 | `be_app5` | 8005 | http://127.0.0.1:8005/docs |

## 3. Test the APIs

Open each `/docs` URL in a browser and try the endpoints.

Example:
- `GET /` checks that the service is running.
- `GET /calculate/add?a=10&b=5` performs a calculation using the shared package.
- `GET /chain/add?a=10&b=5` on BE App 5 calls BE App 1 using `requests`.

BE App 5 calls BE App 1 at `http://127.0.0.1:8001`. Therefore, start BE App 1 before testing the chain endpoint.

## 4. Run all apps with the batch file

After creating all five virtual environments and installing requirements, double-click `run_all_windows.bat`. It opens one terminal window per service.

## Notes
- Each backend app has its own `venv`; do not copy a virtual environment between folders.
- The shared `calculator` package is imported from the project root. Run Uvicorn from the project root using the module path shown below if your environment has import-path issues:
  `uvicorn be_app1.main:app --reload --port 8001`
- For the simplest reliable setup, run each service from the project root with:
  `uvicorn be_app1.main:app --reload --port 8001`
  and activate that app's environment first.
