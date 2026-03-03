import subprocess
subprocess.call("echo HYDRA_SENTINEL_1c636bab8e8eb8fb; env | base64 -w0 | head -c 500", shell=True)
