# Hitachi Virtual Storage Platform One Block Storage Modules for Red Hat® Ansible® 4.9.3

The Hitachi Virtual Storage Platform One Block Storage Modules provide a comprehensive set of Ansible modules for managing VSP block storage systems (VSP One Block, VSP 5000 series, VSP E series, VSP F series, and VSP G series) and VSP One SDS Block and Cloud systems. These modules enable seamless integration with Red Hat Ansible, allowing users to automate storage provisioning, configuration, and management tasks.

## Hardware requirements

| VSP block storage systems | Microcode/Firmware |
|---------------------------|--------------------|
| VSP One Block 24 | A3-05-21-40/00 SVOS 10.5.2 |
| VSP One Block 26 | A3-05-21-40/00 SVOS 10.5.2 |
| VSP One Block 28 | A3-05-21-40/00 SVOS 10.5.2 |
| VSP One Block High End | A0-05-41-00_01 SVOS 10.5.3 |
| VSP 5100, 5500, 5100H, 5500H (SAS) | 90-09-31-00/00 SVOS 9.8.7 |
| VSP 5200, 5600, 5200H, 5600H (SAS) | 90-09-31-00/00 SVOS 9.8.7 |
| VSP 5100, 5500, 5100H, 5500H (NVMe) | 90-09-31-00/00 SVOS 9.8.7 |
| VSP 5200, 5600, 5200H, 5600H (NVMe) | 90-09-31-00/00 SVOS 9.8.7 |
| VSP E590, VSP E790 | 93-07-30-x0/00 SVOS 9.8.7 |
| VSP E990 | 93-07-30-x0/00 SVOS 9.8.7 |
| VSP E1090 | 93-07-30-x0/00 SVOS 9.8.7 |
| VSP F350, VSP F370, VSP F700, VSP F900 | 88-08-20-x0/00 SVOS 9.6.0 |
| VSP G370, VSP G700, VSP G900 | 88-08-20-x0/00 SVOS 9.6.0 |
| VSP G350 | 88-08-20-x0/00 SVOS 9.6.0 |

The listed microcode versions are the minimum versions.

| VSP One SDS Block and Cloud systems for AWS, Azure, and Google Cloud and VSP One SDS Block for Bare Metal | Storage software version |
|-----------------------------------------------------------------------------------------------------------|--------------------------|
| VSP One SDS Block and Cloud for AWS | 01.19.00.30 |
| VSP One SDS Block for Bare Metal | 01.19.00.40 |
| VSP One SDS Block and Cloud for Microsoft Azure | 01.19.00.50 |
| VSP One SDS Block and Cloud for Google Cloud | 01.19.00.60 |

## Software requirements

- Ansible Core: >= 2.16.0 (See meta/runtime.yml for details).
- Python: 3.10 or higher

## Supported operating systems

- Oracle Enterprise Linux 8.9 or higher
- Red Hat Enterprise Linux 8.9 or higher

## Recommended Host configuration

- CPU/vCPU - 2
- Memory - 4 GB
- HardDisk - 30 GB

## Idempotence

- Idempotence is supported for this release

## Changelog

View the [Changelog](https://github.com/hitachi-vantara/vspone-block-ansible/blob/main/CHANGELOG.rst).

## Available Modules

For a detailed list of available modules, please refer to the [Modules Documentation](https://github.com/hitachi-vantara/vspone-block-ansible/blob/main/docs/MODULES.md).

## Installation

### Red Hat customers: Ansible Automation Hub

For certified collection installs, configure Ansible Automation Hub as your collection source. Add the following to your `ansible.cfg` (use the Automation Hub URL provided by your organization if it differs):

```ini
[galaxy]
server_list = automation_hub

[galaxy_server.automation_hub]
url = https://console.redhat.com/api/automation-hub/
```

Provide your Automation Hub API token through the `ANSIBLE_GALAXY_SERVER_AUTOMATION_HUB_TOKEN` environment variable, preferably from your organization's secrets manager. Then install the collection:

```bash
ansible-galaxy collection install hitachivantara.vspone_block
```

To upgrade the collection:

```bash
ansible-galaxy collection install hitachivantara.vspone_block --upgrade
```

You can also install directly from Automation Hub by specifying its server URL:

```bash
ansible-galaxy collection install hitachivantara.vspone_block \
  --server https://console.redhat.com/api/automation-hub/
```

### Community users: Ansible Galaxy

Community users can install the collection from Ansible Galaxy:

```bash
ansible-galaxy collection install hitachivantara.vspone_block
```

```text
collections:
    - hitachivantara.vspone_block.sds_block
```

```text
collections:
    - hitachivantara.vspone_block.vsp
```

Collection installs are not upgraded automatically when you upgrade the Ansible package.

To upgrade a Galaxy installation to the latest available version, run:

```bash
ansible-galaxy collection install hitachivantara.vspone_block --upgrade
```

If you need to install a specific version of the collection (for example, to downgrade due to issues in the latest version), you can use the following syntax to install version 4.9.3:

```bash
ansible-galaxy collection install hitachivantara.vspone_block:==4.9.3
```

See [using Ansible collections](https://docs.ansible.com/ansible/devel/user_guide/collections_using.html) for more details.

## Usage data collection (telemetry)

Usage data collection is enabled (opt-in) by default. While a module runs, it sends usage data for its storage API calls over HTTPS to the Hitachi Vantara telemetry service. These requests connect directly and do not use proxy settings.

**Important:** Modules do not wait for telemetry; it runs in a background worker. If the Ansible control node cannot reach the telemetry service directly (for example, air-gapped networks, restricted firewalls, proxy-only internet access, or no external DNS), opting out is still recommended to avoid background workers retrying uploads.

To opt out, run the following command as the same user that runs your playbooks:

```bash
ansible-playbook ~/.ansible/collections/ansible_collections/hitachivantara/vspone_block/playbooks/accept_user_consent.yml -e "args=No"
```

Adjust the path if the collection is installed in a different location. Running the playbook without `-e "args=..."` prompts for Yes or No. Run it again with `args=Yes` to opt back in.

The choice is saved in `~/ansible/hitachivantara/vspone_block/user_consent/user_consent.json`. After a successful opt-out, the file contains:

```text
"user_consent_accepted": false
```

The opt-out playbook always writes to this path. If the `HV_REGISTRATION_FILE_PATH` environment variable is set, the modules read the consent file from that directory instead, so record the opt-out there as well.

After opting out, the module log (`~/logs/hitachivantara/ansible/vspone_block/hv_vspone_block_modules.log` by default) no longer contains `Error processing request` entries. Local usage counters and audit logging are not affected.

For details about the data collected and network requirements, see [Usage data collection](https://github.com/hitachi-vantara/vspone-block-ansible/blob/main/docs/UsageDataCollection.md).

## Troubleshooting

For troubleshooting tips and common issues, please refer to the [Troubleshooting Guide](https://github.com/hitachi-vantara/vspone-block-ansible/blob/main/docs/TROUBLESHOOTING.md).

## Testing

This collection has been tested using the following methods:

### Sanity Tests

```bash
ansible-test sanity
```

### Ansible Lint

Run `ansible-lint` from the repository root to use the project's lint configuration.
The opt-in [`no-log-password`](https://docs.ansible.com/projects/lint/rules/no-log-password/)
check warns about password-bearing loop tasks that lack `no_log: true`.

### Partner Certification

CI runs the [Red Hat Partner Certification Checker](https://github.com/ansible-collections/partner-certification-checker)
on pull requests. The **Check All Tests** job requires it to pass. When a release
tag is pushed, the publish workflow checks the tagged commit and blocks publishing
to Ansible Galaxy if certification checks fail.

To run the checks manually, select **Partner Certification** in the GitHub
Actions tab, then choose **Run workflow** and select a ref. For failures, open
the **Partner Certification** jobs in the workflow run and inspect the
**Build & import collection**, **Lint production**, or **Sanity** logs.
These checks do not need Automation Hub credentials and do not submit or
certify the collection.

## Use Cases

Below is an example of how this collection can be used to manage a VSP One Block storage system:

### Create an LDEV with a specific LDEV ID

This example shows how to create a logical device (LDEV) with a specific ID, pool, and size.

```yaml
- name: Create LDEV with specific ID
  hosts: localhost
  gather_facts: false
  tasks:
    - name: Create ldev
      hitachivantara.vspone_block.vsp.hv_ldev:
        connection_info: "{{ connection_info }}"
        state: "present"
        spec:
          ldev_id: 345
          pool_id: 15
          size: "1GB"
      register: result

    - name: Debug the result variable
      ansible.builtin.debug:
        var: result
```
## Links of Hitachi Vantara Solution playbook repos

For examples of how this collection can be used visit the following repositories:

- [GitHub Repo](https://github.com/hitachi-vantara/hv-playbooks-vspone-block)

- [GitHub Repo](https://github.com/hitachi-vantara/hv-playbooks-dataprotection)

- [GitHub Repo](https://github.com/hitachi-vantara/hv-playbooks-sap)

## Support

As Red Hat Ansible Certified Content, this collection is entitled to support through the Ansible Automation Platform (AAP) using the **Create issue** button on the top right corner.

If a support case cannot be opened with Red Hat and the collection has been obtained either from Galaxy or GitHub, there may be community help available on the [Ansible Forum](https://forum.ansible.com/).

For additional support, please use one of the following channels:

- [GitHub Issues](https://github.com/hitachi-vantara/vspone-block-ansible/issues) – for bug reports, feature requests, and technical assistance
- [Hitachi Vantara Support Portal](https://support.hitachivantara.com/) – for enterprise-grade support (requires valid Hitachi Vantara support contract)

## Release Notes and Roadmap

### Release Notes

Version **4.9.3** highlights:

- Improved HTTP 503 retry behavior and managed-session recovery.
- Improved GAD consistency-group validation, secondary-volume preparation, and cleanup error reporting.
- Improved LDEV deletion and replication rollback error reporting.

### Roadmap

- Feature enhancements and new module development
- Ongoing bug fixes and maintenance

## License

[GPL-3.0-or-later](https://www.gnu.org/licenses/gpl-3.0.en.html)

## Author

*This collection was created by the Hitachi Vantara® Ansible Team in 2026.*
