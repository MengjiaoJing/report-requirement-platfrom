#!/usr/bin/env python3
"""
经营报表需求提交平台 - 一键部署脚本
支持通过 GitHub Pages 自动部署到公网
"""

import os
import sys
import subprocess
import json
import time

def print_header(text):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def print_step(num, text):
    print(f"  [{num}] {text}")

def get_project_dir():
    return os.path.dirname(os.path.abspath(__file__))

def run(cmd, cwd=None):
    result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    return result.stdout.strip() + result.stderr.strip(), result.returncode

def check_git():
    print_step("1", "检查 Git 环境...")
    output, code = run("git --version")
    if code != 0:
        print("  [错误] 未找到 Git，请先安装 Git")
        print("  下载地址: https://git-scm.com/download/win")
        sys.exit(1)
    print(f"  Git 已就绪: {output}")
    return True

def setup_git_repo(project_dir):
    print_step("2", "初始化 Git 仓库...")
    run("git init", project_dir)
    run("git checkout -b main", project_dir)
    print("  Git 仓库已初始化")

def commit_files(project_dir):
    print_step("3", "提交项目文件...")
    run("git add -A", project_dir)
    run('git commit -m "经营报表需求提交平台 - 初始版本"', project_dir)
    print("  文件已提交")

def create_remote():
    print_step("4", "创建远程仓库...")
    print()
    print("  请输入你的 GitHub 用户名: ", end="", flush=True)
    username = input().strip()
    print("  请输入你的 GitHub Personal Access Token: ", end="", flush=True)
    token = input().strip()

    repo_name = "report-requirement-platform"
    auth = f"{username}:{token}"

    # Create repo via GitHub API
    cmd = f'curl -s -u "{auth}" -X POST https://api.github.com/user/repos -H "Accept: application/vnd.github+json" -d \'{{"name":"{repo_name}","description":"经营报表需求提交平台"}}\''
    output, code = run(cmd)

    if "already exists" in output.lower():
        print(f"  仓库已存在: {repo_name}")
    else:
        print("  远程仓库创建成功")

    remote_url = f"https://{auth}@github.com/{username}/{repo_name}.git"
    run(f"git remote add origin {remote_url}", get_project_dir())

    return username, repo_name, token

def push_to_github():
    print_step("5", "推送代码到 GitHub...")
    output, code = run("git push -u origin main --force", get_project_dir())
    if code != 0:
        print(f"  推送可能遇到问题: {output}")
    else:
        print("  代码推送成功")

def enable_pages(username, repo, token):
    print_step("6", "启用 GitHub Pages...")
    auth = f"{username}:{token}"

    cmd = (
        f'curl -s -X POST '
        f'-u "{auth}" '
        f'-H "Accept: application/vnd.github+json" '
        f'https://api.github.com/repos/{username}/{repo}/pages '
        f'-d \'{{"source":{{"branch":"main","path":"/"}}}}\''
    )
    output, _ = run(cmd)

    try:
        data = json.loads(output)
        url = data.get("html_url", "")
        print(f"  GitHub Pages 已启用")
        if url:
            print(f"\n{'='*60}")
            print(f"  你的网站已部署: {url}")
            print(f"{'='*60}")
            print(f"\n  注意: GitHub Pages 首次部署需要 1-2 分钟生效")
            print(f"  如果暂时打不开，请稍后重试")
            return
    except:
        pass

    print(f"\n{'='*60}")
    print(f"  你的网站地址: https://{username}.github.io/{repo}/")
    print(f"{'='*60}")
    print(f"\n  如果无法自动启用 Pages，请手动操作:")
    print(f"  1. 打开 https://github.com/{username}/{repo}")
    print(f"  2. 进入 Settings > Pages")
    print(f"  3. Source 选择 main, / (root), 点击 Save")

def main():
    print_header("经营报表需求提交平台 - GitHub Pages 部署")

    project_dir = get_project_dir()

    check_git()
    setup_git_repo(project_dir)
    commit_files(project_dir)

    username, repo, token = create_remote()
    push_to_github()
    enable_pages(username, repo, token)

    print(f"\n  部署完成！\n")

if __name__ == "__main__":
    main()
