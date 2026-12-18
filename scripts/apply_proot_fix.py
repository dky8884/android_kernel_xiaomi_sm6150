from pathlib import Path

ptrace_path = Path("kernel/ptrace.c")
if not ptrace_path.exists():
  raise SystemExit("kernel/ptrace.c not found")

src = ptrace_path.read_text()

# Ensure cgroup_leave_frozen(true) is called after freezable_schedule()
# in the ptrace-stop path to prevent D-state hang on clone3/fork+pipe
# (termux/proot#417).
target = "freezable_schedule();"
replacement = "freezable_schedule();\n\tcgroup_leave_frozen(true);"

if "cgroup_leave_frozen(true)" in src:
  print("Patch already present in kernel/ptrace.c")
elif target in src:
  ptrace_path.write_text(src.replace(target, replacement, 1))
  print("Applied cgroup_leave_frozen(true) after freezable_schedule()")
else:
  print("WARNING: Target line not found; inspect kernel/ptrace.c manually.")
