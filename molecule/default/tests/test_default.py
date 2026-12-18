import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')

EL_DISTROS = ('rocky', 'rhel', 'centos', 'almalinux', 'oracle')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_postgres_package_installed(host):
    pkg_name = 'postgresql19-server' if host.system_info.distribution in EL_DISTROS else 'postgresql-19'
    pkg = host.package(pkg_name)

    assert pkg.is_installed


def test_postgres_cluster_running(host):
    svc_name = 'postgresql-19' if host.system_info.distribution in EL_DISTROS else 'postgresql@19-main'
    svc = host.service(svc_name)

    assert svc.is_running
