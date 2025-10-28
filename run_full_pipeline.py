
import os, subprocess, time
import mlflow
import matplotlib.pyplot as plt

def run(cmd): return subprocess.run(cmd, shell=True).returncode

def main():
    log = "verify_reproducibility_v9.log"
    with open(log,"w",encoding="utf-8") as f: f.write("Reproducibility Log v9\n")

    stages=[("prepare","python src/proyecto/data.py"),
            ("features","python src/proyecto/features.py"),
            ("verify_eda","python src/proyecto/verify_eda.py"),
            ("eda_visuals","python src/proyecto/eda_visuals.py"),
            ("train_all","python src/proyecto/models_train_all.py"),
            ("inference","python src/proyecto/inference.py")]
    times={}
    for name,cmd in stages:
        t0=time.time(); code=run(cmd); dt=time.time()-t0; times[name]=dt
        with open(log,"a",encoding="utf-8") as f: f.write(f"{name}: {'OK' if code==0 else 'FAIL'} ({dt:.2f}s)\n")

    os.makedirs("metrics", exist_ok=True)
    plt.figure(figsize=(6,4))
    plt.barh(list(times.keys()), list(times.values())); plt.title("Execution Times per Stage – v9"); plt.tight_layout()
    out_fig="metrics/execution_times.png"; plt.savefig(out_fig); plt.close()

    mlflow.set_experiment("ObesityPredictionV9")
    with mlflow.start_run(run_name="verify_reproducibility_v9"):
        mlflow.log_artifact(log)
        if os.path.exists(out_fig): mlflow.log_artifact(out_fig)

    print("Done. Artifacts logged to MLflow.")

if __name__=="__main__":
    main()
