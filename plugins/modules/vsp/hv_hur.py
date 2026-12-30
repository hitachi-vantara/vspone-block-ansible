#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2021, [ Hitachi Vantara ]
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type


DOCUMENTATION = """
---
module: hv_hur
short_description: Manages HUR pairs on VSP block storage systems.
description:
  - This module allows for the creation, deletion, splitting, swap splitting, re-syncing and swap-resyncing of HUR pairs on VSP block storage systems.
  - For examples, go to URL
    U(https://github.com/hitachi-vantara/vspone-block-ansible/blob/main/playbooks/vsp_direct/hur.yml)
version_added: '3.1.0'
author:
  - Hitachi Vantara LTD (@hitachi-vantara)
requirements:
  - python >= 3.10
attributes:
  check_mode:
    description: Determines if the module should run in check mode.
    support: none
extends_documentation_fragment:
- hitachivantara.vspone_block.common.gateway_note
- hitachivantara.vspone_block.common.connection_with_type
- hitachivantara.vspone_block.common.hur_note
notes:
  - The output parameters C(entitlement_status), C(subscriber_id), and C(partner_id) were removed in version 3.4.0.
    These were deprecated due to internal API simplification and are no longer supported.
options:
  state:
    description: The level of the HUR pairs task.
    type: str
    required: false
    choices: ['present', 'absent', 'split', 'resync', 'resize', 'expand', 'swap_split', 'swap_resync', 'takeover']
    default: 'present'
  storage_system_info:
    description: Information about the storage system. This field is an optional field.
    type: dict
    required: false
    suboptions:
      serial:
        description: The serial number of the storage system.
        type: str
        required: false
  secondary_connection_info:
    description: Information required to establish a connection to the secondary storage system.
    required: false
    type: dict
    suboptions:
      address:
        description: IP address or hostname of the secondary storage system.
        type: str
        required: true
      username:
        description: Username for authentication for the secondary storage system if api_token is not provided.
        type: str
        required: false
      password:
        description: Password for authentication for the secondary storage system if api_token is not provided.
        type: str
        required: false
      api_token:
        description: Value of the lock token to operate on locked resources.
        type: str
        required: false
      suppress_validate_cert_warning:
        description:
          - Whether to suppress the SSL certificate validation warning.
          - When set to V(false) (default), a warning is displayed if certificate validation is disabled.
          - Set to V(true) to suppress the warning.
        type: bool
        required: false
        default: false
      validate_cert:
        description:
          - Whether to validate the storage system SSL certificate.
          - When set to V(false) (default), certificate validation is disabled. A security warning
            will be displayed unless O(connection_info.suppress_validate_cert_warning) is V(true).
          - Set to V(true) to enable certificate validation. When V(true), provide
            O(connection_info.ca_cert) if the storage system uses a self-signed certificate.
          - >
            Note: Starting with major version 5.0, the default value will change to V(true).
            It is strongly recommended to enable certificate validation in production environments.
        type: bool
        required: false
        default: false
      ca_cert:
        description:
          - Path to a CA certificate file or directory on the Ansible control node used to
            verify the storage system SSL certificate.
          - Required when O(connection_info.validate_cert) is V(true) and the storage system
            uses a self-signed or privately issued certificate.
          - Accepts a PEM file path or a directory of hashed CA certificates.
        type: str
        required: false
      client_cert:
        description:
          - Path to client SSL certificate file or CA certificate directory for mutual TLS authentication.
          - Must be provided together with O(connection_info.client_key).
        type: str
        required: false
      client_key:
        description:
          - Path to the client private key file for mutual TLS authentication.
          - Must be provided together with O(connection_info.client_cert).
        type: str
        required: false
  spec:
    description: Specification for the HUR pairs task.
    type: dict
    required: true
    suboptions:
      primary_volume_id:
        description: Primary volume id. Required for the Create HUR pair in new copy group
          /Create HUR pair with existing copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair
          /Create HUR pair with provisioned_secondary_volume_id
          /Create HUR pair with provisioned_secondary_volume_id and hostgroups
          /Create HUR pair and debug result
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
        type: str
        required: false
      primary_volume_journal_id:
        description: Primary volume journal id. Required for the Create HUR pair in new copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-ISCSI pair
          /Create HUR pair with provisioned_secondary_volume_id
          /Create HUR pair with provisioned_secondary_volume_id and hostgroups
          /Create HUR pair and debug result
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
          Optional for the Create HUR-NVMe pair task.
        type: int
        required: false
      secondary_volume_journal_id:
        description: Secondary volume journal id. Required for the Create HUR pair in new copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-ISCSI pair
          /Create HUR pair with provisioned_secondary_volume_id
          /Create HUR pair with provisioned_secondary_volume_id and hostgroups
          /Create HUR pair and debug result
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
          Optional for the Create HUR-NVMe pair task.
        type: int
        required: false
      copy_group_name:
        description: Name of the copy group. Required for the Create HUR pair in new copy group
          /Create HUR pair with existing copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair
          /Create HUR pair with provisioned_secondary_volume_id
          /Create HUR pair with provisioned_secondary_volume_id and hostgroups
          /Split HUR pair
          /Resync HUR pair
          /Swap-Split HUR pair
          /Swap-Resync HUR pair
          /Delete HUR pair
          /Expand HUR pair
          /Secondary volume takeover HUR pair
          /Create HUR pair and debug result
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
        type: str
        required: false
      copy_pair_name:
        description: Name of the copy pair. Required for the Create HUR pair in new copy group
          /Create HUR pair with existing copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair
          /Create HUR pair with provisioned_secondary_volume_id
          /Create HUR pair with provisioned_secondary_volume_id and hostgroups
          /Split HUR pair
          /Resync HUR pair
          /Swap-Split HUR pair
          /Swap-Resync HUR pair
          /Delete HUR pair
          /Expand HUR pair
          /Secondary volume takeover HUR pair
          /Create HUR pair and debug result
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
        type: str
        required: false
      consistency_group_id:
        description: Consistency group ID. Optional for the Create HUR pair in new copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair
          /Create HUR pair and debug result
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
        type: int
        required: false
      local_device_group_name:
        description: Name of the local device group name.
          Optional for the Create HUR pair in new copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair
          /Split HUR pair
          /Resync HUR pair
          /Swap-Split HUR pair
          /Swap-Resync HUR pair
          /Delete HUR pair
          /Create HUR pair and debug result
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
        type: str
        required: false
      remote_device_group_name:
        description: Name of the remote device group name.
          Optional for the Create HUR pair in new copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair
          /Split HUR pair
          /Resync HUR pair
          /Swap-Split HUR pair
          /Swap-Resync HUR pair
          /Delete HUR pair
          /Create HUR pair and debug result
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
          Required for the Secondary volume takeover HUR pair task.
        type: str
        required: false
      mirror_unit_number:
        description: Mirror Unit Id.
          Optional for the Create HUR pair in new copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair
          /Create HUR pair with provisioned_secondary_volume_id
          /Create HUR pair with provisioned_secondary_volume_id and hostgroups
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
        type: int
        choices: [0, 1, 2, 3]
        required: false
        aliases: ['mirror_unit_id']
      secondary_pool_id:
        description: Id of dynamic pool on the secondary storage where the secondary volume will be created.
          Required for the Create HUR pair in new copy group
          /Create HUR pair with existing copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair
          /Create HUR pair and debug result
          /Create HUR-iSCSI pair and debug result
          /Create HUR-NVMe pair and debug result tasks.
        type: int
        required: false
      secondary_hostgroup:
        description: Deprecated. Use secondary_hostgroups instead.
        type: dict
        required: false
        suboptions:
          name:
            description: Name of the host group on the secondary storage system.
            type: str
            required: true
          port_id:
            description: Port ID of the host group on the secondary storage system. port field is deprecated, port_id should be used instead.
            type: str
            required: true
            aliases: ['port']
          lun_id:
            description: LUN ID can be provided along with host group on the secondary storage system.
            type: int
            required: false
      secondary_hostgroups:
        description: List of hostgroup objects for the secondary volume.
          Required for the Create HUR pair in new copy group
          /Create HUR pair with existing copy group
          /Create a HUR pair using a range for secondary volume ID
          /Create HUR pair with provisioned_secondary_volume_id and hostgroups tasks.
          Optional for the Create HUR pair and debug result task.
        type: list
        elements: dict
        required: false
        suboptions:
          name:
            description: Name of the host group on the secondary storage system.
              Required for the Create HUR pair in new copy group
              /Create HUR pair with existing copy group
              /Create a HUR pair using a range for secondary volume ID
              /Create HUR pair with provisioned_secondary_volume_id and hostgroups
              /Create HUR pair and debug result tasks.
            type: str
            required: true
          port_id:
            description: Port ID of the host group on the secondary storage system.
              Required for the Create HUR pair in new copy group
              /Create HUR pair with existing copy group
              /Create a HUR pair using a range for secondary volume ID
              /Create HUR pair with provisioned_secondary_volume_id and hostgroups
              /Create HUR pair and debug result tasks.
              port field is deprecated, port_id should be used instead.
            type: str
            required: true
            aliases: ['port']
          lun_id:
            description: LUN ID of the host group on the secondary storage system.
              Optional for the Create HUR pair in new copy group
              /Create HUR pair with existing copy group tasks.
              Required for the Create HUR pair with provisioned_secondary_volume_id and hostgroups task.
            type: int
            required: false
      secondary_iscsi_targets:
        description: The list of iscsi targets on the secondary storage device.
          Required for the Create HUR-ISCSI pair task.
          Optional for the Create HUR-iSCSI pair and debug result task.
        type: list
        elements: dict
        required: false
        suboptions:
          name:
            description: ISCSI target name. Required for the Create HUR-ISCSI pair
              /Create HUR-iSCSI pair and debug result tasks.
            type: str
            required: true
          port_id:
            description: Port ID. Required for the Create HUR-ISCSI pair
              /Create HUR-iSCSI pair and debug result tasks.
              port field is deprecated, port_id should be used instead.
            type: str
            required: true
            aliases: ['port']
          lun_id:
            description: LUN ID. Required for the Create HUR-ISCSI pair
              /Create HUR-iSCSI pair and debug result tasks.
            type: int
            required: false
      secondary_nvm_subsystem:
        description: NVM subsystem details of the secondary volume.
          Required for the Create HUR-NVMe pair task.
          Optional for the Create HUR-NVMe pair and debug result task.
        type: dict
        required: false
        suboptions:
          name:
            description: Name of the NVM subsystem on the secondary storage system.
              Required for the Create HUR-NVMe pai
              /Create HUR-NVMe pair and debug result tasks.
            type: str
            required: true
          paths:
            description: Host NQN paths information on the secondary storage system.
              Required for the Create HUR-NVMe pair
              /Create HUR-NVMe pair and debug result tasks.
            type: list
            elements: str
            required: false
      fence_level:
        description: Specifies the primary volume fence level setting and determines if the host is denied access or continues to access
            the primary volume when the pair is suspended because of an error. This is an optional field.
        type: str
        required: false
        choices: ['ASYNC']
        default: 'ASYNC'
      allocate_new_consistency_group:
        description: Specify whether to allocate a new consistency group.
        type: bool
        required: false
        default: false
      enable_delta_resync:
        description:
          - Specify whether to create the HUR pair as a delta-resync pair, for example
            the delta-resync leg of a 3DC configuration.
          - When true, the pair is created suspended for delta resync without an initial copy.
            This is equivalent to setting I(do_delta_resync_suspend=true), and I(do_initial_copy)
            is not sent to the storage system.
        type: bool
        required: false
        default: false
      is_consistency_group:
        description: Specify whether to enable consistency group.
        type: bool
        required: false
        default: false
      do_delta_resync_suspend:
        description:
          - Specify whether to create the HUR pair suspended for delta resync.
          - When true, I(do_initial_copy) is not sent to the storage system.
          - Cannot be false when I(enable_delta_resync=true).
        type: bool
        required: false
      is_new_group_creation:
        description: Specify whether to enable new group creation.
        type: bool
        required: false
      is_svol_readwriteable:
        description: Specify whether to enable secondary volume read writeable.
          Optional for Split HUR pair task.
        type: bool
        required: false
      secondary_storage_serial_number:
        description: Secondary storage serial number.
        type: int
        required: false
      path_group_id:
        description: >
          Optional for the Create HUR pair in new copy group
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair tasks.
          Specify the path group ID in the range from 0 to 255. If you are unsure don't use this parameter.
          If you omit this value or specify 0, the lowest path group ID in the specified path group is used.
        type: int
        required: false
      new_volume_size:
        description: New volume size. Required for the Expand HUR pair task.
        type: str
        required: false
      provisioned_secondary_volume_id:
        description: ID of the provisioned secondary volume that you want to use for the HUR pair creation.
          Required for the Create HUR pair with provisioned_secondary_volume_id
          /Create HUR pair with provisioned_secondary_volume_id and hostgroups tasks.
        type: str
        required: false
      begin_secondary_volume_id:
        description: >
          Specify beginning ldev id for LDEV range for svol.
          Required for the Create a HUR pair using a range for secondary volume ID task.
          If this field is specified, end_secondary_volume_id must also be specified.
          If this field is not specified, Ansible modules will try to create SVOL ID same as the PVOL ID if available,
          otherwise it will use the first available LDEV ID.
        required: false
        type: str
      end_secondary_volume_id:
        description: >
          Specify end ldev id for LDEV range for svol.
          Required for the Create a HUR pair using a range for secondary volume ID task.
          If this field is specified, begin_secondary_volume_id must also be specified.
          If this field is not specified, Ansible modules will try to create SVOL ID same as PVOL ID iff available,
          otherwise it will use the first available LDEV ID.
        required: false
        type: str
      do_initial_copy:
        description: Perform initial copy. This is an optional field during create operation.
        type: bool
        required: false
        default: true
      is_data_reduction_force_copy:
        description: Force copy for data reduction.
          Optional for the Create HUR pair in new copy group
          /Create HUR-NVMe pair
          /Create HUR-ISCSI pair tasks.
        type: bool
        required: false
        default: true
      should_delete_svol:
        description: Specify true to delete the SVOL. Optional for the Delete HUR pair task.
        type: bool
        required: false
        default: false
"""

EXAMPLES = """
- name: Create a HUR pair in new copy group
  hitachivantara.vspone_block.vsp.hv_hur:
    state: "present"
    connection_info:
      address: storage1.company.com
      username: "admin"
      password: "secret"
    secondary_connection_info:
      address: storage2.company.com
      username: "admin"
      password: "secret"
    spec:
      copy_group_name: hur_copy_group_name_1
      copy_pair_name: hur_copy_pair_name_1
      primary_volume_id: 234
      secondary_pool_id: 0
      primary_volume_journal_id: 11
      secondary_volume_journal_id: 12
      local_device_group_name: hur_copy_group_name_1P_
      remote_device_group_name: hur_copy_group_name_1S_
      consistency_group_id: 0
      secondary_hostgroups:
        - name: hg_1
          port_id: CL1-A
          lun_id: 5
      mirror_unit_number: 0

- name: Create a HUR pair in existing copy group
  hitachivantara.vspone_block.vsp.hv_hur:
    state: "present"
    connection_info:
      address: storage1.company.com
      username: "admin"
      password: "secret"
    secondary_connection_info:
      address: storage2.company.com
      username: "admin"
      password: "secret"
    spec:
      copy_group_name: "hur_copy_group_name_1"
      copy_pair_name: "hur_copy_pair_name_2"
      primary_volume_id: 334
      secondary_pool_id: 0
      secondary_hostgroups:
        - name: hg_1
          port_id: CL1-A

- name: Split HUR pair
  hitachivantara.vspone_block.vsp.hv_hur:
    state: "split"
    connection_info:
      address: storage1.company.com
      username: "admin"
      password: "secret"
    secondary_connection_info:
      address: storage2.company.com
      username: "admin"
      password: "secret"
    spec:
      local_device_group_name: hur_local_device_group_name_3
      remote_device_group_name: hur_remote_device_group_name_3
      copy_group_name: hur_copy_group_name_3
      copy_pair_name: hur_copy_pair_name_3
      is_svol_readwriteable: true

- name: Resync HUR pair
  hitachivantara.vspone_block.vsp.hv_hur:
    state: "resync"
    connection_info:
      address: storage1.company.com
      username: "admin"
      password: "secret"
    secondary_connection_info:
      address: storage2.company.com
      username: "admin"
      password: "secret"
    spec:
      local_device_group_name: hur_local_device_group_name_3
      remote_device_group_name: hur_remote_device_group_name_3
      copy_group_name: hur_copy_group_name_3
      copy_pair_name: hur_copy_pair_name_3

- name: Delete HUR pair
  hitachivantara.vspone_block.vsp.hv_hur:
    state: "absent"
    connection_info:
      address: storage1.company.com
      username: "admin"
      password: "secret"
    secondary_connection_info:
      address: storage2.company.com
      username: "admin"
      password: "secret"
    spec:
      local_device_group_name: hur_local_device_group_name_3
      remote_device_group_name: hur_remote_device_group_name_3
      copy_group_name: hur_copy_group_name_3
      copy_pair_name: hur_copy_pair_name_3
"""

RETURN = r"""
hur_info:
  description: Newly created HUR pair object.
  returned: success
  type: dict
  contains:
    consistency_group_id:
      description: Consistency group ID.
      type: int
      sample: 51
    copy_group_name:
      description: Name of the copy group.
      type: str
      sample: "snewar_hur_copy_group_12"
    copy_pair_name:
      description: Name of the copy pair.
      type: str
      sample: "snewar_hur_copy_pair_12"
    copy_rate:
      description:  Deprecated. Copy rate.
      type: int
      sample: -1
    fence_level:
      description: Fence level setting.
      type: str
      sample: "ASYNC"
    local_device_group_name:
      description:
        - Name of the local device group to retrieve TrueCopy pair information for.
      type: str
      sample: "hur_bulk_cg_1P_"
    port:
      description: Deprecated. Use port_id instead.
      type: str
      sample: 1
    mirror_unit_id:
      description: Deprecated. Use mirror_unit_number instead.
      type: int
      sample: 1
    mirror_unit_number:
      description: Mirror unit number.
      type: int
      sample: 1
    primary_journal_id:
      description: Primary journal Id.
      type: int
      sample: 25
    primary_journal_pool:
      description: Deprecated. Use primary_journal_id instead.
      type: int
      sample: 25
    primary_volume_id:
      description: Primary volume ID.
      type: int
      sample: 6442
    primary_volume_id_hex:
      description: Hexadecimal representation of the primary volume ID.
      type: str
      sample: "00:19:2A"
    primary_volume_status:
      description: Primary volume status.
      type: str
      sample: "PAIR"
    primary_volume_storage_id:
      description: Deprecated. Use primary_volume_storage_serial_number instead.
      type: str
      sample: "810050"
    primary_volume_storage_serial_number:
      description: Storage serial number of the primary volume.
      type: str
      sample: "810050"
    pvol_status:
      description: Deprecated. Use primary_volume_status instead.
      type: str
      sample: "PAIR"
    pvol_storage_device_id:
      description: Deprecated. PVOL storage device ID.
      type: str
      sample: "A34000810050"
    remote_device_group_name:
      description:
        - Name of the remote device group to retrieve TrueCopy pair information for.
      type: str
      sample: "hur_bulk_cg_1S_"
    remote_mirror_copy_pair_id:
      description: Deprecated. Remote mirror copy pair ID.
      type: str
      sample: "A34000810050,spcA34000810045A34000810050,spcA34000810045A34000810050,spcA34000810050A34000810045,spc-7331-6442"
    secondary_journal_id:
      description: Secondary journal ID.
      type: int
      sample: 25
    secondary_journal_pool:
      description: Deprecated. Use secondary_journal_id instead.
      type: int
      sample: 25
    secondary_volume_id:
      description: Secondary volume ID.
      type: int
      sample: 7331
    secondary_volume_id_hex:
      description: Hexadecimal representation of the secondary volume ID.
      type: str
      sample: "00:1C:A3"
    secondary_volume_storage_id:
      description: Deprecated. Use secondary_volume_storage_serial_number instead.
      type: str
      sample: "810045"
    secondary_volume_storage_serial_number:
      description: Storage serial number of the secondary volume.
      type: str
      sample: "810045"
    svol_status:
      description: SVOL status.
      type: str
      sample: "PAIR"
    svol_storage_device_id:
      description: Deprecated. SVOL storage device ID.
      type: str
      sample: "A34000810045"
"""


from ansible.module_utils.basic import AnsibleModule

from ansible_collections.hitachivantara.vspone_block.plugins.module_utils.common.vsp_utils import (
    VSPHurArguments,
    VSPParametersManager,
)
from ansible_collections.hitachivantara.vspone_block.plugins.module_utils.reconciler.vsp_hur import (
    VSPHurReconciler,
)
from ansible_collections.hitachivantara.vspone_block.plugins.module_utils.common.hv_log import (
    Log,
)
from ansible_collections.hitachivantara.vspone_block.plugins.module_utils.common.hv_log_decorator import (
    LogDecorator,
)
from ansible_collections.hitachivantara.vspone_block.plugins.module_utils.common.ansible_common import (
    validate_ansible_product_registration,
)


@LogDecorator.debug_methods
class VSPSHurManager:

    def __init__(self):
        self.logger = Log()
        self.argument_spec = VSPHurArguments().hur()
        self.module = AnsibleModule(
            argument_spec=self.argument_spec,
            supports_check_mode=False,
        )
        try:

            self.params_manager = VSPParametersManager(self.module.params)
            self.connection_info = self.params_manager.get_connection_info()
            self.secondary_connection_info = (
                self.params_manager.get_secondary_connection_info()
            )
            self.storage_serial_number = self.params_manager.get_serial()
            self.spec = self.params_manager.hur_spec()
            self.state = self.params_manager.get_state()
            if self.secondary_connection_info:
                self.spec.secondary_connection_info = self.secondary_connection_info

        except Exception as e:
            self.logger.writeException(e)
            self.module.fail_json(msg=str(e))

    def apply(self):
        self.logger.writeInfo("=== Start of HUR operation. ===")

        registration_message = validate_ansible_product_registration()
        try:

            data = self.hur_module()
            if data is None:
                data = []

        except Exception as e:
            self.logger.writeError(str(e))
            self.logger.writeInfo("=== End of HUR operation. ===")
            self.module.fail_json(msg=str(e))

        resp = {
            "changed": self.connection_info.changed,
            "hur_info": data,
        }

        if self.spec.comments:
            resp["msg"] = self.spec.comments

        if registration_message:
            resp["user_consent_required"] = registration_message

        self.logger.writeInfo(f"{resp}")
        self.logger.writeInfo("=== End of HUR operation. ===")
        self.module.exit_json(**resp)

    def hur_module(self):
        reconciler = VSPHurReconciler(
            self.connection_info,
            self.storage_serial_number,
            self.state,
            self.secondary_connection_info,
        )
        result = reconciler.reconcile_hur(self.spec)
        return result


def main(module=None):
    """
    :return: None
    """
    obj_store = VSPSHurManager()
    obj_store.apply()


if __name__ == "__main__":
    main()
