import os
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True)

def write_package_json(dest_dir):
    pkg_json = os.path.join(dest_dir, "package.json")
    if not os.path.exists(pkg_json):
        with open(pkg_json, "w") as f:
            f.write('{\n  "dependencies": {\n    "typescript": "4.7.4"\n  }\n}\n')

def install(install_path):
    src_dir = os.path.dirname(__file__)
    node_modules_path = os.path.join(src_dir, "node_modules/typescript")
    bin_path = os.path.join(install_path, "bin")
    os.makedirs(bin_path, exist_ok=True)

    # Copy node_modules
    shutil.copytree(os.path.join(src_dir, "node_modules"), os.path.join(install_path, "node_modules"), dirs_exist_ok=True)

    # Link tsc/tsserver
    for cmd in ["tsc", "tsserver"]:
        src = os.path.join(install_path, "node_modules/typescript/bin", cmd)
        dst = os.path.join(bin_path, cmd)
        if os.path.exists(dst):
            os.remove(dst)
        os.symlink(src, dst)

if __name__ == "__main__":
    install_path = os.environ["REZ_BUILD_INSTALL_PATH"]
    this_dir = os.path.dirname(__file__)

    write_package_json(this_dir)
    run_cmd("npm install", cwd=this_dir)
    install(install_path)
