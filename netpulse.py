import ipaddress
import platform
import subprocess


def analyze_subnet(cidr_input: str) -> dict | None:
  """Calculates network details from a CIDR string (e.g., 192.168.1.0/24)."""
  try:
    network = ipaddress.ip_network(cidr_input, strict=False)
    hosts = list(network.hosts())

    return {
        "network_address": str(network.network_address),
        "broadcast_address": str(network.broadcast_address),
        "netmask": str(network.netmask),
        "usable_hosts_count": len(hosts),
        "first_usable": str(hosts[0]) if hosts else "N/A",
        "last_usable": str(hosts[-1]) if hosts else "N/A",
    }
  except ValueError as e:
    print(f"[!] Invalid IP/CIDR format: {e}")
    return None


def ping_host(ip_address: str) -> bool:
  """Sends a single ICMP ping to check if a host is reachable."""
  param = "-n" if platform.system().lower() == "windows" else "-c"
  command = ["ping", param, "1", ip_address]

  result = subprocess.run(
      command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
  )
  return result.returncode == 0


def run_diagnostics(targets: list[str]) -> dict[str, str]:
  """Iterates through a list of IPs/domains and logs their status."""
  report = {}
  print("\n--- Running Reachability Diagnostics ---")
  for target in targets:
    is_up = ping_host(target)
    status = "ONLINE" if is_up else "UNREACHABLE"
    report[target] = status
    print(f"Host: {target:<18} | Status: {status}")
  return report


if __name__ == "__main__":
  print("=== NetPulse: Subnet & Connectivity Analyzer ===")

  # 1. Subnetting Analysis
  sample_cidr = input(
      "\nEnter an IP/CIDR block (e.g., 192.168.10.0/26): "
  ).strip()
  subnet_info = analyze_subnet(sample_cidr)

  if subnet_info:
    print("\n--- Subnet Breakdown ---")
    for key, value in subnet_info.items():
      print(f"{key.replace('_', ' ').title():<22}: {value}")

  # 2. Automated Host Diagnostics
  test_hosts = ["8.8.8.8", "1.1.1.1", "127.0.0.1", "192.0.2.1"]
  run_diagnostics(test_hosts)