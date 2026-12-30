==========================================
Hitachivantara.Vspone\_Block Release Notes
==========================================

.. contents:: Topics

v4.9.3
======

Release Summary
---------------

Improved GAD and HUR operations, telemetry, retry and session handling, LDEV deletion reliability, and security.

Bugfixes
--------

- Enforced HTTPS and server certificate validation for software update uploads.
- Fixed GAD creation failures involving pre-provisioned secondary volumes and consistency-group IDs, including explicit ID 0.
- Fixed HUR delta-resync pair creation for 3DC configurations.
- Fixed an issue where CHAP credentials were exposed in audit logs.
- Fixed an issue where secondary LDEV IDs were not assigned during GAD operations.
- Fixed an issue with expanding GAD volumes while in a locked state.
- Fixed bulk LDEV shredding to use the correct volume ID and process repeated IDs only once.
- Fixed the "No LDEV found" error during GAD bulk operations.
- Improved GAD secondary-volume cleanup and error reporting, including preserving the original storage error.
- Improved HTTP 503 retry handling with exponential backoff and support for valid Retry-After headers.
- Improved Python 3.14 compatibility, including a storage-device initialization fix.
- Improved TrueCopy and HUR bulk rollback to attempt cleanup on both storage systems and retain creation and cleanup diagnostics.
- Improved protection of sensitive values in task output, logs, audit records, and support bundles.
- Improved retry and session recovery handling to preserve request timeouts, headers, authentication tokens, and independent retry limits.
- Improved session renewal, cleanup, and error reporting for non-JSON HTTP responses.
- Improved single and bulk LDEV deletion failure reporting, preserving individual errors, comments, and confirmed partial changes.
- Improved telemetry handling by moving uploads out of the provisioning path and improving error handling.
- Updated collection metadata, lint configuration, and workflows for Red Hat certification requirements.

v4.9.2
======

Release Summary
---------------

Source consistency and sanity compliance corrections for Red Hat certification.

Bugfixes
--------

- Removed the remaining unused legacy exception logging method and its stale linter exclusion. The other source and sanity-file cleanup from the public 4.9.2 certification changes was already present in the internal baseline.

v4.9.1
======

Release Summary
---------------

Documentation and metadata updates required for Red Hat certification.

Minor Changes
-------------

- Applied Ansible sanity compliance fixes required for Red Hat certification.

Bugfixes
--------

- Fixed locked GAD secondary-volume cleanup causing "No free LDEV" errors on recreation.


v4.9
====

Release Summary
---------------

The following features and enhancements are new to VSP One Block Storage Modules for Red Hat Ansible:

Major Changes
-------------

- Added bulk volume operation support for the "hv_vsp_one_volume" module.
- Added bulk server operation support for the "hv_vsp_one_server" module.
- Added SSL support for all Ansible modules.
- Improved Ansible telemetry user consent handling. Consent is enabled by default, and users are prompted up to three times with an option to withdraw consent. Users can withdraw consent by running ``accept_user_consent.yml``; consent remains enabled until explicitly withdrawn.
- Improved "hv_resource_group" operation performance, significantly reducing processing time by 80%.


v4.8.4
======

Release Summary
---------------

Documentation and metadata updates required for Red Hat certification.

Minor Changes
-------------

- Updated README.md with Ansible Automation Hub installation instructions for Red Hat customers and clarified Ansible Galaxy installation guidance for community users.
- Corrected deprecation warning text in meta/runtime.yml for hv_journal_volume_facts and hv_journal_volume.

v4.8.3
======

Release Summary
---------------

The following features and enhancements are new to VSP One Block Storage Modules for Red Hat Ansible:

Minor Changes
-------------

- Added support for SVOS 10.5.4 VSP One B24/B26/B28 storage models.
- Fixed an issue where external path group facts returned an empty external path.
- Fixed an issue where creating a GAD pair failed with "No free LDEV found in the range."
- Fixed an issue where adding an iSCSI target to a VSM returned empty output.
- Fixed an issue where the IQN was blank in iSCSI target facts.
- Fixed an issue where the WWN was blank in host group facts.
- Fixed an issue affecting VSM creation for B-series storage.
- Fixed an issue where an external LDEV could not be created on the first ELUN in local storage for Hitachi UVM.

v4.8.2
======

Release Summary
---------------

The following features and enhancements are new to VSP One Block Storage Modules for Red Hat Ansible:

Minor Changes
-------------

- Added a new input parameter "force_create" in the "gad_bulk" module to allow GAD pair creation even when resources are locked, must be used only within the "resource_management_with_lock" module.
- Added a new playbook "remote_replication_gad" in the resource_management_with_lock module.
- Added a new state "forced_present" in the gad module to allow GAD pair creation even when resources are locked, must be used only within the "resource_management_with_lock" module.
- Added support for SVOS 10.5.3 NVMe_FC management "nvm_subsystems" and "nvm_subsystem_facts",( with the limitation that port configuration migration from FC to NVMe_FC) for VSP One BHE storage models.
- Added support for input parameter wait_for_final_state for following module hv_snapshot.
- Removed the input parameters "delete_mode" and "allow_volume_access_after_force_delete" from the "hv_vsp_one_gad" module.

v4.8.1
======

Release Summary
---------------

Documentation and metadata updates required for Red Hat certification.

Minor Changes
-------------

- Adjusted galaxy.yml to exclude development configurations (like .ansible-lint) from the collection tarball.
- Modified .ansible-lint configuration to remove the 'command-instead-of-module' skip-list rule to comply with Red Hat standards.
- Updated README.md to reference meta/runtime.yml for ansible-core versioning.

v4.8.0
======

Release Summary
---------------

This release adds support for SVOS 10.5.3 for VSP One BHE storage models. It introduces
new GAD management modules specifically for VSP One BHE storage systems.

Minor Changes
-------------

- Added a new "hv_vsp_one_gad" module for creation, suspend, resync and delete of GAD pairs on VSP one BHE storages.
- Added a new "hv_vsp_one_gad_consistency_group" module for suspend and resync of GAD pairs in a consistency group on VSP one BHE storages.
- Added a new "hv_vsp_one_gad_consistency_group_facts" module for getting the GAD pair details in a consistency group on VSP one BHE Storages.
- Added a new "hv_vsp_one_gad_facts" module for getting the GAD pair details on VSP one BHE Storages.
- Added following tasks to "hv_gad_bulk" module - Batch create GAD pairs with host groups with matching volume IDs
- Added following tasks to "hv_hur_bulk" module - Create HUR pair in bulk mode with matching volume IDs
- Added support for SVOS 10.5.3 for VSP One BHE storage models.

New Modules
-----------

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_vsp_one_gad - Manages GAD pairs on VSP One block storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_gad_consistency_group - Manages GAD pairs in a consistency group on VSP One block storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_gad_consistency_group_facts - Retrieves consistency group of GAD pairs from VSP One storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_gad_facts - Retrieves GAD (Global\-Active Device) information from VSP One storage systems.

v4.7.0
======

Release Summary
---------------

This release adds support for VSP One SDS Block version 1.19.00, SVOS 9.8.7 for VSP 5100/5500 &
VSP 5200/5600, SVOS 10.5.2 for VSP One B24/B26/B28, and Ansible core version 2.20. It introduces
new bulk modules for GAD, host groups, HUR, iSCSI targets, LDEVs, and TrueCopy, new automation
roles for GAD, HUR, quorum disk, and journal provisioning, and renames multiple input and output
parameters across many modules for improved consistency. Two deprecated playbooks have also been
removed.

Minor Changes
-------------

- Added a new "hv_gad_bulk" module for batch creation of multiple GAD pairs on VSP block storage systems.
- Added a new "hv_hg_bulk" module for bulk host group management operations with multithreading support for parallel processing across multiple ports on VSP block storage systems.
- Added a new "hv_hur_bulk" module for bulk creation of HUR pairs on VSP block storage systems.
- Added a new "hv_iscsi_target_bulk" module for bulk iSCSI target management operations with multithreading support for parallel processing across multiple ports on VSP block storage systems.
- Added a new "hv_ldev_bulk" module for bulk operations on logical devices (LDEVs) on VSP block storage systems.
- Added a new "hv_truecopy_bulk" module for bulk creation of TrueCopy pairs in VSP block storage systems.
- Added new "hv_vsp_create_primary_and_secondary_diskless_quorum_disk" role for automated diskless quorum disk creation on VSP block storage systems.
- Added new "hv_vsp_create_primary_and_secondary_quorum_disk" role for automated disk-based quorum disk creation on VSP block storage systems.
- Added new "hv_vsp_gad_pairs_creation" role to automate GAD pairs provisioning on VSP block storage systems.
- Added new "hv_vsp_hur_pairs_creation" role to automate HUR pairs provisioning on VSP block storage systems.
- Added new "hv_vsp_primary_secondary_journal_creation" role for automated journal creation on VSP block storage systems.
- Added support for Ansible core version 2.20.
- Added support for SVOS 10.5.2 for VSP One B24/B26/B28 storage models.
- Added support for SVOS 9.8.7 for VSP 5100/5500 & VSP 5200/5600 storage models.
- Added support for VSP One SDS Block version 1.19.00.
- Added support for input parameter "copy_pace" to the "hv_shadow_image_pair", "hv_gad", "hv_hur", "hv_truecopy", and "hv_journal" modules.
- Added support to "hv_ldev" module to create ldev on a specific resource group.
- Added support to "hv_resource_group" module to add multiple hostgroups by ids of a port to an existing Resource Group by ID.
- Added support to "hv_resource_group" module to add multiple hostgroups by providing a range of IDs of a port to an existing Resource Group by ID.
- Added support to "hv_resource_group" module to remove multiple hostgroups by ids of a port from an existing Resource Group by ID.
- Added support to "hv_resource_group" module to remove multiple hostgroups by providing a range of IDs of a port from an existing Resource Group by ID.
- Added support to "hv_storagepool" module to stop the shrink operation of a storage pool.

Breaking Changes / Porting Guide
--------------------------------

- Renamed the following input and output parameters in the "hv_gad" module - "mu_number" to "mirror_unit_number".
- Renamed the following input and output parameters in the "hv_hg" module - "nick_name" to "nickname", "ports" to "port_ids", "port" to "port_id", "should_delete_all_ldevs" to "should_delete_all_volumes".
- Renamed the following input and output parameters in the "hv_hg_facts" module - "nick_name" to "nickname", "ports" to "port_ids", "port" to "port_id".
- Renamed the following input and output parameters in the "hv_hur" module - "mirror_unit_id" to "mirror_unit_number", "primary_journal_pool" to "primary_journal_id", "secondary_journal_pool" to "secondary_journal_id".
- Renamed the following input and output parameters in the "hv_iscsi_target" module - "nick_name" to "nickname", "ports" to "port_ids", "port" to "port_id", "should_delete_all_ldevs" to "should_delete_all_volumes".
- Renamed the following input and output parameters in the "hv_iscsi_target_facts" module - "nick_name" to "nickname", "ports" to "port_ids", "port" to "port_id".
- Renamed the following input and output parameters in the "hv_ldev" module - "parity_group" to "parity_group_id".
- Renamed the following input and output parameters in the "hv_resource_group" module - "start_ldev" to "begin_ldev_id", "end_ldev" to "end_ldev_id", "parity_groups" to "parity_group_ids", "ports" to "port_ids", "port" to "port_id".
- Renamed the following input and output parameters in the "hv_resource_group_facts" module - "ports" to "port_ids", "port" to "port_id".
- Renamed the following input and output parameters in the "hv_sds_block_compute_port" module - "nick_name" to "nickname".
- Renamed the following input and output parameters in the "hv_sds_block_journal" module - "mirror_unit" to "mirror_unit_number".
- Renamed the following input and output parameters in the "hv_sds_block_remote_iscsi_port" module - "remote_ip_address" to "remote_storage_port_ip_address".
- Renamed the following input and output parameters in the "hv_shadow_image_pair" module - "pvol_mu_number" to "mirror_unit_number" , "copy_pace_track_size" to "copy_pace".
- Renamed the following input and output parameters in the "hv_snapshot" module - "mirror_unit_id" to "mirror_unit_number".
- Renamed the following input and output parameters in the "hv_snapshot_group" module - "mirror_unit_id" to "mirror_unit_number".
- Renamed the following input and output parameters in the "hv_storage_port" module - "ports" to "port_ids", "port" to "port_id".
- Renamed the following input and output parameters in the "hv_storage_port_facts" module - "ports" to "port_ids", "port" to "port_id".
- Renamed the following input and output parameters in the "hv_vsp_one_server" module - "nick_name" to "nickname".
- Renamed the following input and output parameters in the "hv_vsp_one_server_facts" module - "nick_name" to "nickname".
- Renamed the following input and output parameters in the "hv_vsp_one_server_hba_facts" module - "nick_name" to "nickname".
- Renamed the following output parameters in the "hv_gad" module - "primary_volume_storage_id" to "primary_volume_storage_serial_number", "secondary_volume_storage_id" to "secondary_volume_storage_serial_number".
- Renamed the following output parameters in the "hv_gad_facts" module - "primary_volume_storage_id" to "primary_volume_storage_serial_number", "secondary_volume_storage_id" to "secondary_volume_storage_serial_number".
- Renamed the following output parameters in the "hv_hur" module - "pvol_status" to "primary_volume_status", "svol_status" to "secondary_volume_status", "storage_serial_number" to "primary_volume_storage_serial_number", "secondary_storage_serial" to "secondary_volume_storage_serial_number".
- Renamed the following output parameters in the "hv_hur_facts" module - "mirror_unit_id" to "mirror_unit_number", "primary_journal_pool" to "primary_journal_id", "secondary_journal_pool" to "secondary_journal_id", "pvol_status" to "primary_volume_status", "svol_status" to "secondary_volume_status", "primary_storage_serial" to "primary_volume_storage_serial_number", "secondary_storage_serial" to "secondary_volume_storage_serial_number".
- Renamed the following output parameters in the "hv_ldev_facts" module - "parity_group" to "parity_group_id".
- Renamed the following output parameters in the "hv_resource_group_facts" module - "start_ldev" to "begin_ldev_id", "end_ldev" to "end_ldev_id", "parity_groups" to "parity_group_ids", "ports" to "port_ids", "port" to "port_id".
- Renamed the following output parameters in the "hv_shadow_image_pair_facts" module - "mirror_unit_id" to "mirror_unit_number", "pvol_host_groups" to "primary_volume_host_groups", "pvol_iscsi_targets" to "primary_volume_iscsi_targets", "pvol_nvm_subsystem_name" to "primary_volume_nvm_subsystem_name", "svol_host_groups" to "secondary_volume_host_groups", "svol_iscsi_targets" to "secondary_volume_iscsi_targets", "svol_nvm_subsystem_name" to "secondary_volume_nvm_subsystem_name".
- Renamed the following output parameters in the "hv_snapshot_facts" module - "mirror_unit_id" to "mirror_unit_number", "pvol_host_groups" to "primary_volume_host_groups", "pvol_iscsi_targets" to "primary_volume_iscsi_targets", "pvol_nvm_subsystem_name" to "primary_volume_nvm_subsystem_name", "svol_host_groups" to "secondary_volume_host_groups", "svol_iscsi_targets" to "secondary_volume_iscsi_targets", "svol_nvm_subsystem_name" to "secondary_volume_nvm_subsystem_name", "pvol_processing_status" to "primary_volume_processing_status", "svol_processing_status" to "secondary_volume_processing_status".
- Renamed the following output parameters in the "hv_snapshot_group_facts" module - "mirror_unit_id" to "mirror_unit_number".
- Renamed the following output parameters in the "hv_truecopy" module - "pvol_status" to "primary_volume_status", "svol_status" to "secondary_volume_status", "storage_serial_number" to "primary_volume_storage_serial_number".
- Renamed the following output parameters in the "hv_truecopy_facts" module - "pvol_status" to "primary_volume_status", "svol_status" to "secondary_volume_status", "storage_serial_number" to "primary_volume_storage_serial_number".
- Renamed the following output parameters in the "hv_vsp_one_volume_facts" module - "start_volume_id" to "begin_volume_id".

Deprecated Features
-------------------

- The old parameter names renamed in this release are retained as aliases for backward compatibility but will be removed in the next major release. Affected parameters across modules are - "start_ldev", "end_ldev", "parity_groups", "ports", "port" (hv_resource_group, hv_resource_group_facts), "ports", "port" (hv_storage_port, hv_storage_port_facts), "mirror_unit" (hv_sds_block_journal), "nick_name", "should_delete_all_ldevs" (hv_hg, hv_iscsi_target), "nick_name" (hv_hg_facts, hv_iscsi_target_facts, hv_sds_block_compute_port, hv_vsp_one_server, hv_vsp_one_server_facts, hv_vsp_one_server_hba_facts), "parity_group" (hv_ldev, hv_ldev_facts), "remote_ip_address" (hv_sds_block_remote_iscsi_port), "start_volume_id" (hv_vsp_one_volume_facts), "mirror_unit_id", "primary_journal_pool", "secondary_journal_pool" (hv_hur), "mirror_unit_id", "pvol_status", "svol_status", "primary_storage_serial", "secondary_storage_serial", "primary_journal_pool", "secondary_journal_pool" (hv_hur_facts), "mu_number" (hv_gad), "pvol_status", "svol_status", "storage_serial_number" (hv_truecopy, hv_truecopy_facts, hv_hur), "secondary_storage_serial" (hv_hur), "primary_volume_storage_id", "secondary_volume_storage_id" (hv_gad, hv_gad_facts), "mirror_unit_id" (hv_snapshot, hv_snapshot_group, hv_snapshot_facts, hv_snapshot_group_facts), "pvol_host_groups", "pvol_iscsi_targets", "pvol_nvm_subsystem_name", "svol_host_groups", "svol_iscsi_targets", "svol_nvm_subsystem_name", "pvol_processing_status", "svol_processing_status" (hv_snapshot_facts), "pvol_mu_number", "copy_pace_track_size" (hv_shadow_image_pair), "mirror_unit_id", "pvol_host_groups", "pvol_iscsi_targets", "pvol_nvm_subsystem_name", "svol_host_groups", "svol_iscsi_targets", "svol_nvm_subsystem_name" (hv_shadow_image_pair_facts).

Removed Features (previously deprecated)
----------------------------------------

- Removed playbooks "ddp_pool.yml" and "ddp_pool_facts.yml".

Bugfixes
--------

- Fixed performance for "hv_snapshot_group_facts" module.

New Modules
-----------

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_gad_bulk - Manages batch GAD pairs on VSP block storage systems.
- hitachivantara.vspone_block.vsp.hv_hg_bulk - Manages host groups in bulk on VSP block storage system with parallel processing.
- hitachivantara.vspone_block.vsp.hv_iscsi_target_bulk - Manages iscsi targets in bulk mode on VSP block storage systems.
- hitachivantara.vspone_block.vsp.hv_ldev_bulk - Manages multiple logical devices (LDEVs) in bulk on VSP block storage systems.
- hitachivantara.vspone_block.vsp.hv_truecopy_bulk - Manages bulk TrueCopy pairs on VSP block storage systems.

v4.6.1
======

Release Summary
---------------

This release includes minor changes and bug fixes.

Minor Changes
-------------

- Added notes to module documentation indicating that a few modules are not supported for BHE and higher models.
- Other minor bug fixes.

v4.6.0
======

Release Summary
---------------

This release adds support for Mainframe z16 and SVOS 10.5.1, introduces multiple new modules for
VSP One SDS Block and Cloud systems (audit logging, event logs, journaling, licensing, login
messages, and external authentication), and expands capabilities across VSP block storage modules
including storage pools, LDEVs, snapshots, host groups, and facts modules.

Minor Changes
-------------

- Added "playbooks/vsp_direct/vsp_storage_connection_session_example.yml" as a sample playbook demonstrating session-based storage operations.
- Added a new "hv_pav_alias" module to manage PAV (Parallel Access Volume) alias assignments for Mainframe based VSP block storage systems.
- Added a new "hv_pav_alias_facts" module to gather facts about PAV aliases from Mainframe based VSP block storage systems.
- Added a new "hv_sds_block_audit_log_setting" module to support configuration of audit log settings on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_audit_log_setting_facts" module to retrieve audit log setting from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_dump_log_file" module to retrieve and dump log information from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_dump_log_status_facts" module to retrieve and dump log status information from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_event_log_setting_facts" module to retrieve event log setting from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_event_logs_facts" module to retrieve event logs with various filtering options from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_journal" module to create and update journals on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_journal_facts" module to retrieve journal details from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_license" module to manage license on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_license_facts" module to retrieve license from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_license_setting" module to modify license warning threshold settings for VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_license_setting_facts" module to retrieve license setting from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_login_message" module to update the message configured to be displayed on the GUI login window and CLI warning banner of the VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_login_message_facts" module to retrieve the message configured to be displayed on the GUI login window and CLI warning banner of the VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_storage_external_auth_server_setting" module to configure external authentication server settings on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_storage_external_auth_server_setting_facts" module to retrieve external authentication server settings from the VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_storage_user_auth_setting" module to configure external authentication server settings on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_storage_user_auth_setting_facts" module to retrieve user authentication settings from VSP One SDS Block and Cloud systems.
- Added a new "hv_session" module to generate and discard session on VSP block storage systems.
- Added a new "hv_session_facts" module to retrieve information about sessions on VSP block storage systems.
- Added a new "hv_snapshot_family_facts" module to retrieve information about snapshot family of the provided LDEV ID from VSP block storage systems.
- Added a new "hv_supported_host_mode_facts" module to retrieve detailed information about supported host mode options available in a given VSP block storage system.
- Added a new "hv_vclone_parent_volume_facts" module to retrieve information about virtual clone parent volume from VSP block storage systems.
- Added support for Mainframe z16.
- Added support for SVOS 10.5.1.
- Added support to "hv_ddp_pool" module for DDP pool creation with RAID6.
- Added support to "hv_hg" module for present/unpresent multiple LDEVs to/from hostgroups across multiple ports.
- Added support to "hv_hg" module to support host group's lun paths.
- Added support to "hv_ldev" module to create DRS LDEV without deduplication and compression.
- Added support to "hv_ldev" module to create ESE Mainframe LDEV with cylinder and emulation type.
- Added support to "hv_ldev" module to create Mainframe LDEV with cylinder and emulation type in a parity group.
- Added support to "hv_ldev" module to create Mainframe LDEV with cylinder and emulation type.
- Added support to "hv_ldev" module to create TSE Mainframe LDEV with cylinder and emulation type.
- Added support to "hv_ldev" module to stop the normal format for all volumes.
- Added support to "hv_ldev_facts" module output to include Mainframe, vClone and other new properties.
- Added support to "hv_ldev_facts" module to get information about multiple LDEVs by their IDs.
- Added support to "hv_paritygroup_facts" module output to include Mainframe and other new properties.
- Added support to "hv_resource_group_facts" module to get basic information about all resource groups including meta resource group information.
- Added support to "hv_sds_block_cluster" module to stop the storage cluster.
- Added support to "hv_snapshot" module to create or convert a snapshot pair to vClone depending on the snapshot pair status.
- Added support to "hv_snapshot" module to optionally delete secondary volume using should_delete_svol parameter.
- Added support to "hv_snapshot" module to restore a snapshot pair from vClone.
- Added support to "hv_snapshot_facts" module output to include vClone-related properties.
- Added support to "hv_snapshot_group" module to create or convert a snapshot pair to vClone by snapshot group name.
- Added support to "hv_snapshot_group" module to restore snapshot group from vClone.
- Added support to "hv_snapshot_group" module to restore the snapshot pairs using group name and wait for the final state of all snapshots.
- Added support to "hv_snapshot_group_facts" module output to include vClone-related properties.
- Added support to "hv_storage_port_facts" module output to include Mainframe and other new properties.
- Added support to "hv_storagepool" module output to include pool volumes information.
- Added support to "hv_storagepool" module to create a mainframe HDP storage pool using parity group and cylinder.
- Added support to "hv_storagepool" module to shrink a storage pool using list of pool volume IDs and delete pool volumes.
- Added support to "hv_storagepool" module to shrink a storage pool using list of pool volume IDs.
- Added support to "hv_storagepool" module to shrink a storage pool using start and end pool volume IDs.
- Added support to "hv_storagepool" module to stop the shrink operation of a storage pool.
- Added support to "hv_storagepool_facts" module output to include pool volumes information.
- Added support to "hv_storagepool_facts" module to get all mainframe storage pools with cache info for VSP 5XXX series storage.
- Added support to "hv_storagepool_facts" module to get all mainframe storage pools with extended info.
- Added support to "hv_storagepool_facts" module to get all mainframe storage pools.
- Added support to "hv_storagesystem_facts" module output to include "is_compression_acceleration_available" status.
- Added support to "hv_vsp_one_volume" module to create DRS volume without deduplication and compression.
- Added support to "hv_vsp_one_volume_facts" module output to include Mainframe, vClone and other new properties.
- Enhanced the performance of the "hv_gad_facts" module's task by implementing thread pool and batch processing.
- Enhanced the performance of the "hv_hg_facts" module's task by implementing parallel calls.
- Enhanced the performance of the "hv_ldev_facts" module's task by implementing thread pool and batch processing.

New Modules
-----------

Sds Block
~~~~~~~~~

- hitachivantara.vspone_block.sds_block.hv_sds_block_audit_log_setting - Manages Hitachi SDS block storage system audit log settings.
- hitachivantara.vspone_block.sds_block.hv_sds_block_audit_log_setting_facts - Get audit log setting from SDS Block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_dump_log_file - Dumps log information from SDS Block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_dump_log_status_facts - Dumps log status information from SDS Block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_event_log_setting - Manages Hitachi SDS block storage system event log settings.
- hitachivantara.vspone_block.sds_block.hv_sds_block_event_log_setting_facts - Get event log setting from SDS Block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_journal - Create and update Journals from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_journal_facts - Retrieve journal information from storage SDS Block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_license - Manage licenses on SDS Block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_license_facts - Get license(s) from SDS Block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_license_setting - Manage license settings for SDS Block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_license_setting_facts - Get license setting from SDS Block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_login_message - Update the login message displayed in the GUI login window and CLI warning banner.
- hitachivantara.vspone_block.sds_block.hv_sds_block_login_message_facts - Get the login message displayed in the GUI login window and CLI warning banner.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_external_auth_server_setting - Manages external authentication server settings on VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_external_auth_server_setting_facts - Get external authentication server settings from the storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_user_auth_setting - Manages external authentication server settings on VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_user_auth_setting_facts - Get user authentication settings from the storage system.

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_pav_alias - Manages PAV (Parallel Access Volume) alias assignments for VSP block storage systems.
- hitachivantara.vspone_block.vsp.hv_pav_alias_facts - retrieves information about PAV aliases from VSP block storage systems.
- hitachivantara.vspone_block.vsp.hv_session - Manages sessions on VSP block storage systems.
- hitachivantara.vspone_block.vsp.hv_session_facts - Retrieves information about sessions on VSP block storage systems.
- hitachivantara.vspone_block.vsp.hv_snapshot_family_facts - Retrieves snapshot family information of the provided LDEV ID from VSP block storage systems.
- hitachivantara.vspone_block.vsp.hv_supported_host_mode_facts - Retrieves supported host mode options information from a specified VSP block storage system.
- hitachivantara.vspone_block.vsp.hv_vclone_parent_volume_facts - Retrieves virtual clone parent volume information from VSP block storage systems.

v4.5.1
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` includes bug fixes for resource group creation with VSP 5XXX series storage systems and various playbook improvements.

Bugfixes
--------

- Resolved resource group creation with VSP 5XXX series storage systems.
- Various playbook fixes and improvements.

v4.5.0
======

Release Summary
---------------

This release introduces comprehensive encryption management capabilities for VSP One SDS Block and Cloud systems,
including new modules for encryption environment settings, key management, and enhanced security features.
The release also adds support for the latest software version 01.18.02 and expands system management
functionality with protection domains, remote path groups, sessions, SNMP settings, spare nodes,
user groups, and web server configurations.

Minor Changes
-------------

- Added a new "hv_sds_block_encryption_environment_setting_facts" module to retrieve encryption environment configuration settings from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_encryption_environment_settings" module to enable or disable encryption functionality on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_encryption_key" module to create and delete encryption keys on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_encryption_key_count_facts" module to retrieve information about the number of encryption keys from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_encryption_key_facts" module to retrieve detailed information about encryption keys from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_protection_domain" module to manage protection domains including creation, modification, and data relocation operations on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_remote_path_group" module to create remote path group, add remote path to a remote path group, remove remote path from remote path group, and delete remote path group on VSP One SDS Block systems.
- Added a new "hv_sds_block_remote_path_group_facts" module to retrieve information about remote path groups from VSP One SDS Block systems.
- Added a new "hv_sds_block_session" module to generate and discard session on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_session_facts" module to retrieve information about sessions on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_snmp_settings" module to manage SNMP settings including agent enablement, version configuration, trap settings, authentication settings, and system group information on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_snmp_settings_facts" module to retrieve SNMP settings including agent status, version configuration, trap settings, authentication settings, and system group information from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_spare_node" module to manage spare node configuration including node identification, fault domain assignment, network configuration, and BMC settings on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_spare_node_facts" module to retrieves spare node information and configuration details from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_storage_system" module to manage storage system configuration including certificate management, cache settings, and other system-level configurations on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_user_group" module to Create and update user groups on VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_user_group_facts" module to retrieve user groups from VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_web_server" module to manages the web server access setting for VSP One SDS Block and Cloud systems.
- Added a new "hv_sds_block_web_server_facts" module to retrieve the web server access setting from VSP One SDS Block and Cloud systems.
- Added support for latest software version 01.18.02 for VSP One SDS Block and Cloud systems.
- Added support to "Add user to user groups" to hv_sds_block_user module.
- Added support to "Delete a user" to hv_sds_block_user module.
- Added support to "Disable encryption for storage pool using ID" to hv_sds_block_storage_pool module.
- Added support to "Disable encryption for storage pool" to hv_sds_block_storage_pool module.
- Added support to "Enable encryption for storage pool by ID" to hv_sds_block_storage_pool module.
- Added support to "Enable encryption for storage pool by name" to hv_sds_block_storage_pool module.
- Added support to "Remove user from user groups" to hv_sds_block_user module.
- Added support to "Update user settings" to hv_sds_block_user module.

New Modules
-----------

Sds Block
~~~~~~~~~

- hitachivantara.vspone_block.sds_block.hv_sds_block_encryption_environment_setting_facts - Retrieves encryption environment settings from VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_encryption_environment_settings - Manages encryption environment settings on VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_encryption_key - Manage encryption keys on VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_encryption_key_count_facts - Get encryption key count information from VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_encryption_key_facts - Retrieves encryption key information from VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_remote_path_group - Manages remote path groups on VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_remote_path_group_facts - Get information about remote path groups from VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_session - Manages sessions on VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_session_facts - Retrieves information about sessions on VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_user_group - Create and update user groups on the storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_web_server - Manages the web server access setting for VSP One SDS Block and Cloud systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_web_server_facts - Get the web server access setting from VSP One SDS Block and Cloud systems.

v4.4.2
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` focuses on improving error handling and introduces limited support for VSP One Block 85 only over Fibre Channel (FC).

Bugfixes
--------

- Resolved issue with quorum disk creation on VSP One Block 85 storage systems.
- Resolved issue with remote connection creation on VSP One Block 85 storage systems.
- Resolved issue with storage system facts retrieval module for VSP One Block 85 storage systems.
- Various additional bug fixes and enhancements for VSP One Block 85 storage systems.

v4.4.1
======

Release Summary
---------------

This minor release of hitachivantara.vspone_block includes bug fixes and improved error handling for VSP One storage systems and VSP One SDS Block storage systems.

Bugfixes
--------

- Resolved issue during GAD pair creation when resource lock is enabled.
- Various additional bug fixes and enhancements for VSP One storage systems and VSP One SDS Block storage systems.

v4.4.0
======

Release Summary
---------------

This release introduces new snapshot management modules for VSP E series and VSP One B2X storages,
along with significant enhancements to SDS Block modules for VPS operations, compute node management,
cluster operations, and volume management. The release focuses on expanding multi-cloud support and
improving operational flexibility across AWS, GCP, Azure, and Bare Metal environments.

Minor Changes
-------------

- Added a new "hv_vsp_one_snapshot" module to create, modify and delete snapshots on VSP E series and VSP One B2X storages.
- Added a new "hv_vsp_one_snapshot_facts" module to retrieve snapshot information from VSP E series and VSP One B2X storages.
- Added a new "hv_vsp_one_snapshot_group" module to manage snapshot group operations on VSP E series and VSP One B2X storages.
- Added a new "hv_vsp_one_snapshot_group_facts" module to retrieve snapshot group information from VSP E series and VSP One B2X storages.
- Added support to "Create a VPS" to hv_sds_block_vps module.
- Added support to "Create a compute node in a VPS by VPS ID" to hv_sds_block_compute_node module.
- Added support to "Create a compute node in a VPS by VPS name" to hv_sds_block_compute_node module.
- Added support to "Create a volume in a VPS by VPS ID" to hv_sds_block_volume module.
- Added support to "Create a volume in a VPS by VPS name" to hv_sds_block_volume module.
- Added support to "Create the cluster configuration file for replace_storage_node export file type for AWS" to hv_sds_block_cluster module.
- Added support to "Create the cluster configuration file for replace_storage_node export file type for GCP" to hv_sds_block_cluster module.
- Added support to "Delete a VPS by ID" to hv_sds_block_vps module.
- Added support to "Delete a VPS by name" to hv_sds_block_vps module.
- Added support to "Delete compute node by name in a VPS by VPS ID" to hv_sds_block_compute_node module.
- Added support to "Delete compute node by name in a VPS by VPS name" to hv_sds_block_compute_node module.
- Added support to "Delete volume by name in a VPS by VPS ID" to hv_sds_block_volume module.
- Added support to "Delete volume by name in a VPS by VPS name" to hv_sds_block_volume module.
- Added support to "Get Snapshots using master volume name in a VPS" to hv_sds_block_snapshot_facts module.
- Added support to "Get compute nodes for a VPS by VPS ID" to hv_sds_block_compute_node_facts module.
- Added support to "Get compute nodes for a VPS by VPS name" to hv_sds_block_compute_node_facts module.
- Added support to "Get volumes for a VPS by VPS ID" to hv_sds_block_volume_facts module.
- Added support to "Get volumes for a VPS by VPS name" to hv_sds_block_volume_facts module.
- Added support to "Import system requirements file for performing replace storage node on Bare metal" to hv_sds_block_cluster module.
- Added support to "Replace storage node in the cluster by storage node ID on AWS" to hv_sds_block_cluster module.
- Added support to "Replace storage node in the cluster by storage node ID on Azure" to hv_sds_block_cluster module.
- Added support to "Replace storage node in the cluster by storage node ID on Bare Metal" to hv_sds_block_cluster module.
- Added support to "Replace storage node in the cluster by storage node ID on GCP" to hv_sds_block_cluster module.
- Added support to "Update settings of a VPS" to hv_sds_block_vps module.

New Modules
-----------

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_vsp_one_snapshot - Manages snapshots on Hitachi VSP One storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_snapshot_facts - Retrieves snapshot information from Hitachi VSP One storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_snapshot_group - Manages snapshot group operations in Hitachi VSP One storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_snapshot_group_facts - Retrieves snapshot group information from Hitachi VSP One storage systems.

v4.3.0
======

Release Summary
---------------

This release introduces new modules for Hitachi SDS Block storage systems including compute port management, 
remote iSCSI port operations, and software updates. It also adds new VSP One modules for port and server 
management on VSP E series and VSP One B2X storages. Additionally, it includes support for the latest SDS 
Block software version 1.18.1 and various enhancements to existing modules.

Minor Changes
-------------

- Added a new "hv_sds_block_compute_port" module to change the settings and protocol of the compute port on Hitachi SDS Block storage systems.
- Added a new "hv_sds_block_remote_iscsi_port" module to register a remote iSCSI port and delete information about registered remote iSCSI ports on Hitachi SDS Block storage systems.
- Added a new "hv_sds_block_remote_iscsi_port_facts" module to retrieve remote iSCSI ports from Hitachi SDS Block storage systems.
- Added a new "hv_sds_block_software_update_file_facts" module to retrieve information of the update file of the storage software which performed transfer (upload) in the Hitachi SDS Block storage systems.
- Added a new "hv_sds_block_storage_node_bmc_connection" module allows to update the BMC connection settings of Hitachi SDS Block storage systems.
- Added a new "hv_sds_block_storage_software_update" module allows software update and downgrade on Hitachi SDS Block storage systems.
- Added a new "hv_vsp_one_port" module to retrieve volume's information from servers on VSP E series and VSP One B2X storages.
- Added a new "hv_vsp_one_port_facts" module to retrieve port information from VSP E series and VSP One B2X storages.
- Added a new "hv_vsp_one_server" module enables register, modification, and deletion of servers, as well as various server operations on VSP E series and VSP One B2X storages.
- Added a new "hv_vsp_one_server_facts" module to retrieve information about servers from servers on VSP E series and VSP One B2X storages.
- Added a new "hv_vsp_one_server_hba_facts" module to retrieve HBA (Host Bus Adapter) information about servers from servers on VSP E series and VSP One B2X storages.
- Added support for latest software version 1.18.1 for SDS block on AWS, GCP and Bare metal.
- Added support for listing storage node primary role status in the output to hv_sds_block_storage_node_facts module.
- Added support to "Add storage node to the SDS cluster on AWS cloud" to hv_sds_block_cluster module.
- Added support to "Allow CHAP users to access the compute port" to hv_sds_block_compute_port_authentication module
- Added support to "Attach multiple volumes to multiple servers in one operation" to hv_vsp_one_volume module.
- Added support to "Cancel compute port access permission for CHAP users" to hv_sds_block_compute_port_authentication module
- Added support to "Get Drive by ID" to hv_sds_block_drives_facts module
- Added support to "Get Protection Domain Information by ID" to hv_sds_block_protection_domain_facts module
- Added support to "Stop removing storage nodes" to hv_sds_block_cluster module.
- Added support to take ldev input in HEX value in all hitachivantara.vspone_block.vsp modules.
- Updated input parameter name from "saving_setting" to "capacity_saving" in hv_vsp_one_volume module.

New Modules
-----------

Sds Block
~~~~~~~~~

- hitachivantara.vspone_block.sds_block.hv_sds_block_compute_port - Manages compute port on Hitachi SDS Block storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_software_update_file_facts - Get the information of the update file of the storage software which performed transfer (upload) in the storage cluster.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_node_bmc_connection - Manages BMC connection settings for a storage node on Hitachi SDS Block storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_software_update - Manages software update and downgrade on Hitachi SDS Block storage systems.

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_vsp_one_port - Manages port configuration on Hitachi VSP One storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_port_facts - Retrieves port information from Hitachi VSP One storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_server - Manages servers on Hitachi VSP One storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_server_facts - Retrieves server information from Hitachi VSP One storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_server_hba_facts - Retrieves server HBA information from Hitachi VSP One storage systems.

v4.2.0
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` introduces new modules for enhanced storage management, adds Azure support, and delivers various improvements and bug fixes.

Minor Changes
-------------

- Added a new `"hv_sds_block_capacity_management_settings_facts"` module to retrieve capacity management settings from SDS block cluster.
- Added a new `"hv_sds_block_drive"` module to turn ON and Off the drive locator LED, remove a drive from SDS block cluster.
- Added a new `"hv_sds_block_storage_controller"` module to edit storage controller settings on SDS block cluster.
- Added a new `"hv_sds_block_storage_node_bmc_connection_facts"` module to retrieve BMC connection details from SDS block cluster.
- Added a new `"hv_sds_block_storage_pool_estimated_capacity_facts"` module to retrieve storage pool estimated capacity from SDS block cluster on AWS.
- Added a new `"hv_vsp_one_volume"` module to enable creation, modification, and deletion of volumes, as well as attaching and detaching to servers on VSP E series and VSP One B2X storages.
- Added a new `"hv_vsp_one_volume_facts"` module to retrieve volumes information from servers on VSP E series and VSP One B2X storages.
- Added support for SDS block cluster on Microsoft Azure.
- Added support to "Edit storage pool settings" to hv_sds_block_storage_pool module.
- Added support to "Edit the capacity balancing settings" to hv_sds_block_cluster module.
- Added support with new parameters "start_ldev", "end_ldev", "external_parity_groups" to hv_resource_group module.

New Modules
-----------

Sds Block
~~~~~~~~~

- hitachivantara.vspone_block.sds_block.hv_sds_block_capacity_management_settings_facts - Get capacity management settings from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_drive - Manages drive on Hitachi SDS Block storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_controller - Edits the settings for the storage controller on Hitachi SDS Block storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_node_bmc_connection_facts - Get storage node BMC access settings from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_pool_estimated_capacity_facts - Obtains the preliminary calculation results of the storage pool logical capacity (unit TiB).

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_vsp_one_volume - Manages volumes on Hitachi VSP One storage systems.
- hitachivantara.vspone_block.vsp.hv_vsp_one_volume_facts - Retrieves facts about Hitachi VSP One storage system volumes.

v4.1.0
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` adds new modules, enhances existing features, and includes various bug fixes.

Minor Changes
-------------

- Added a new `"hv_journal"` module as a replacement for the `"hv_journal_volume"` module.
- Added a new `"hv_journal_facts"` module as a replacement for the `"hv_journal_volume_facts"` module.
- Added a new `"hv_sds_block_authentication_ticket"` module to create, delete and update authentication tickets.
- Added a new `"hv_sds_block_cluster"` module to add and remove storage nodes from the cluster, and download cluster configuration files.
- Added a new `"hv_sds_block_cluster_config_facts"` module to retrieve information about SDS block cluster configurations.
- Added a new `"hv_sds_block_control_port_facts"` module to retrieve control port information from SDS block cluster.
- Added a new `"hv_sds_block_drives_facts"` module to retrieve drive information from SDS block cluster.
- Added a new `"hv_sds_block_event_logs_facts"` module to retrieve event logs from SDS block cluster.
- Added a new `"hv_sds_block_fault_domain_facts"` module to retrieve fault domains information from SDS block cluster.
- Added a new `"hv_sds_block_internode_port_facts"` module to retrieve internode port information from SDS block cluster.
- Added a new `"hv_sds_block_job_facts"` module to retrieve job details from SDS block cluster.
- Added a new `"hv_sds_block_protection_domain_facts"` module to retrieve protection domains from SDS block cluster.
- Added a new `"hv_sds_block_snapshot"` module to manage snapshots on SDS block cluster.
- Added a new `"hv_sds_block_snapshot_facts"` module to retrieve snapshot information from SDS block cluster.
- Added a new `"hv_sds_block_storage_controller_facts"` module to retrieve storage controller information from SDS block cluster.
- Added a new `"hv_sds_block_storage_network_setting_facts"` module to retrieve storage network settings from SDS block cluster.
- Added a new `"hv_sds_block_storage_node"` module to block and restore storage nodes.
- Added a new `"hv_sds_block_storage_node_facts"` module to retrieve information about storage nodes.
- Added a new `"hv_sds_block_storage_node_network_settings_facts"` module to retrieve storage node network settings from SDS block cluster.
- Added a new `"hv_sds_block_storage_pool"` module to expand storage pools on SDS block cluster.
- Added a new `"hv_sds_block_storage_pool_facts"` module to retrieve storage pools from SDS block cluster.
- Added a new `"hv_sds_block_storage_time_facts"` module to retrieve storage time from SDS block cluster.
- Added a new `"hv_sds_block_user"` module to create and update users on SDS block cluster.
- Added a new `"hv_sds_block_user_facts"` module to retrieve users on SDS block cluster.
- Note `"hv_journal_volume"` and `"hv_journal_volume_facts"` modules will be deprecated from future release.

New Modules
-----------

Sds Block
~~~~~~~~~

- hitachivantara.vspone_block.sds_block.hv_sds_block_authentication_ticket - Manages Hitachi SDS block storage system authentication tickets.
- hitachivantara.vspone_block.sds_block.hv_sds_block_cluster - Manages storage cluster on Hitachi SDS block storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_cluster_config_facts - Retrieves information about configuration of SDS block clusters from Hitachi SDS block storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_control_port_facts - Get control port from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_drives_facts - Get drives from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_event_logs_facts - Get event logs from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_fault_domain_facts - Get fault domains from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_internode_port_facts - Get internode port from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_job_facts - Retrieves information about Hitachi SDS block storage system storage nodes.
- hitachivantara.vspone_block.sds_block.hv_sds_block_protection_domain_facts - Get protection domains  from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_snapshot - Manages snapshots on Hitachi SDS Block storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_snapshot_facts - Gather facts about snapshots on Hitachi SDS Block storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_controller_facts - Get storage_controllers from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_network_setting_facts - Get storage network settings from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_node - Manages storage node on Hitachi VSP storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_node_facts - Retrieves information about Hitachi SDS block storage system storage nodes.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_node_network_settings_facts - Get storage node network settings  from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_pool - Manages storage pool on Hitachi VSP storage systems.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_pool_facts - Retrieves information about Hitachi SDS block storage system storage pools.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_time_facts - Get storage time from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_user - Create and update users from storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_user_facts - Get users from storage system.

v4.0.0
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` adds new modules, enhances existing features, and includes various bug fixes.

Minor Changes
-------------

- Added a new `"hv_audit_log_transfer_dest"` module to set the transfer destinations of audit log files using UDP/TCP ports.
- Added a new `"hv_audit_log_transfer_dest_facts"` module to get information about the transfer destinations of audit log files.
- Added a new `"hv_clpr"` module to create, update, and delete CLPR information.
- Added a new `"hv_clpr_facts"` module to get CLPR information.
- Added a new `"hv_external_paritygroup"` module to assign external volume groups to a CLPR.
- Added a new `"hv_external_paritygroup"` module to change the MP blade assigned to an external volume group.
- Added a new `"hv_server_priority_manager"` module to set, change, and delete Server Priority Manager information.
- Added a new `"hv_server_priority_manager_facts"` module to get Server Priority Manager information.
- Added a new `"hv_snmp_setting"` module to manage SNMP settings.
- Added a new `"hv_snmp_settings_facts"` module to get SNMP settings for a storage system.
- Added a new `"hv_storage_system"` module to set the date and time in a storage system with NTP disabled/enabled.
- Added a new `"hv_storage_system_monitor_facts"` module to get alert, hardware installed, and channel board information.
- Added a new `"hv_upload_file"` module to upload a primary/secondary client certificate file to a storage system for audit log.
- Added support for a secondary volume takeover HUR pair to the `"hv_hur"` module.
- Added support for assigning a CLPR ID to a parity group to the `"hv_paritygroup"` module.
- Added support for changing pool settings by pool name and by pool ID with new parameters to the `"hv_storage_pool"` module.
- Added support for creating a HUR pair with `"provisioned_secondary_volume_id"` to the `"hv_hur"`, `"hv_gad"` and `"hv_truecopy"` modules.
- Added support for creating a pair with `"provisioned_secondary_volume_id"` and hostgroups to the `"hv_hur"` , `"hv_gad"` and `"hv_truecopy"` modules.
- Added support for creating a storage pool with a specific pool ID and LDEV numbers to the `"hv_storage_pool"` module.
- Added support for creating a storage pool with a specific pool ID and start and end LDEV numbers to the `"hv_storage_pool"` module.
- Added support for deleting a pool including pool volumes to the `"hv_storage_pool"` module.
- Added support for getting a list of time zones that can be used in a storage system to the `"hv_storagesystem_facts"` module.
- Added support for getting free LDEV IDs to the `"hv_ldev_facts"` module.
- Added support for initializing the capacity saving function for a pool to the `"hv_storage_pool"` module.
- Added support for performing tier relocation of a pool to the `"hv_storage_pool"` module.
- Added support for restoring a pool to the `"hv_storage_pool"` module.
- Added support for running performance monitoring of a pool to the `"hv_storage_pool"` module.
- Added support for setting the CLPR ID of a volume to the `"hv_ldev"` module.
- Added support for taking over a remote copy group for the HUR replication type to the `"hv_remote_copy_group"` module.
- Enhanced the `"hv_storagepool_facts"` module to support additional output parameters.
- Removed query for ports, quorum disks, journalPools, and freeLogicalUnitList from the `"hv_storagesystem_facts"` module.

Removed Features (previously deprecated)
----------------------------------------

- `hv_gateway_admin_password` module has been removed.
- `hv_gateway_subscriber_facts` module has been removed.
- `hv_gateway_subscriber` module has been removed.
- `hv_gateway_subscription_facts` module has been removed.
- `hv_gateway_unsubscribe_resource` module has been removed.
- `hv_storagesystem` module has been removed.
- `hv_system_facts` module has been removed.
- `hv_uaig_token_facts` module has been removed.

New Modules
-----------

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_audit_log_transfer_dest - This module specifies settings related to the transfer of audit log files from a storage system to the syslog servers.
- hitachivantara.vspone_block.vsp.hv_audit_log_transfer_dest_facts - Retrieves about the settings related to the transfer of audit log files to the syslog servers.
- hitachivantara.vspone_block.vsp.hv_external_paritygroup - Manages assignment of MP blade and CLPR to an External Parity Group from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_server_priority_manager - Manage Server Priority Manager information on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_server_priority_manager_facts - Retrieves Server Priority Manager information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_snmp_settings - Manage SNMP settings on Hitachi Vantara storage systems.
- hitachivantara.vspone_block.vsp.hv_snmp_settings_facts - Retrieves SNMP configuration from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_storage_system - This module specifies storage systems settings like updating the date and time.
- hitachivantara.vspone_block.vsp.hv_storage_system_monitor_facts - Retrieves alerts, hardware installed, and channel boards information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_upload_file - This uploads the files required to set the transfer destination of audit log files.

v3.5.1
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` adds new modules, enhances existing features, and includes various bug fixes.

Bugfixes
--------

- Resolved an issue where adding a path to an external path group for FC and retrieving external path group facts would fail.

v3.5.0
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` introduces several new modules, improves existing functionality and bug fixes.

Minor Changes
-------------

- Added additional parameters primary_volume_device_group_name and secondary_volume_device_group_name to retrieve ShadowImage group details more quickly.
- Added new module `hv_external_paritygroup_facts` to retrieve information about External Parity Group.
- Added new module `hv_external_path_group_facts` to retrieve information about External Path Group.
- Added new module `hv_external_path_group` to manage External Path Groups.
- Added new module `hv_mp_facts` to retrieve MP Blades information from VSP storage models.
- Added support for begin_secondary_volume_id and end_secondary_volume_id to the remote replication modules - hv_gad, hv_hur, hv_truecopy.
- Added support for cloning a Thin Image pair to the hv_snapshot module.
- Added support for cloning pairs in a specified snapshot group to the hv_snapshot_group module.
- Added support for deleting an iSCSI name of an external storage system that is registered to a port on the local storage system to the hv_storage_port module.
- Added support for deleting garbage data for all Thin Image pairs in a snapshot tree to the hv_snapshot module.
- Added support for disconnecting from a volume on the external storage system to the hv_external_volume module.
- Added support for getting a list of LUs defined for a port on an external storage system to the hv_storage_port_facts module.
- Added support for getting a list of ports on an external storage system to the hv_storage_port_facts module.
- Added support for getting information about a specific LU path to the hv_hostgroup_facts module.
- Added support for getting information about a specific LU path to the hv_iscsi_target_facts module.
- Added support for getting information about an iSCSI target of a port on an external storage system to the hv_storage_port_facts module.
- Added support for getting the iSCSI name of an external storage system that is registered to a port on the local storage system to the hv_storage_port_facts module.
- Added support for lun_id for the secondary host group for TC and HUR. For GAD, lun_id and enable_preferred_path are supported.
- Added support for performing a login test on an iSCSI target of an external storage system that is registered to a port on the local storage system to the hv_storage_port module.
- Added support for reclaiming the zero pages of a DP volume to the hv_ldev module.
- Added support for registering an iSCSI name of an external storage system to a port on the local storage system to the hv_storage_port module.
- Added support for releasing the host reservation status by specifying a host group to the hv_hostgroup module.
- Added support for releasing the host reservation status by specifying an iSCSI target to the hv_iscsi_target module.
- Added support for releasing the host reservation status by specifying the LU path to the hv_hostgroup module.
- Added support for releasing the host reservation status by specifying the LU path to the hv_iscsi_target module.
- Added support for setting the nickname for a WWN to the hv_hostgroup module.
- Added support for setting the nickname for an iSCSI name to the hv_iscsi_target module.
- Added support for setting the nickname of an IQN initiator to the hv_iscsi_target module.
- Added the ability to change the settings of the following parameters of an LDEV using the hv_ldev module - data_reduction_process_mode, is_compression_acceleration_enabled, is_relocation_enabled,is_full_allocation_enabled, is_alua_enabled
- Added the ability to format a volume to the hv_ldev module.
- Added the ability to set the nick_name of an iSCSI using the hv_iscsi_target module.
- Added the following new parameters to the output of hv_ldev_facts is_compression_acceleration_enabled, data_reduction_process_mode, is_relocation_enabled, is_full_allocation_enabled
- Added the following parameters to creating an LDEV using the hv_ldev module is_parallel_execution_enabled, start_ldev_id, end_ldev_id, external_parity_group, is_compression_acceleration_enabled
- Enabled host group name together with port ID as identifiers for a host group.
- Enabled the iSCSI target name together with the port ID as identifiers for the iSCSI target.if both ID and name are specified, the ID is used together with the port ID as the iSCSI target identifier.

Bugfixes
--------

- Fixed output details of `host_group_number` and `host_group_id` in `hv_hg` and 'hv_hg_facts' modules to be consistent.

New Modules
-----------

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_external_paritygroup_facts - Retrieves information about External Parity Group from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_external_path_group - Manages External Path Groups in the Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_external_path_group_facts - Retrieves information about External Path Group from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_mp_facts - Retrieves MP blades information from Hitachi VSP storage systems.

v3.4.2
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` bugfixes and improves existing functionality.

Bugfixes
--------

- Fixed the mapping lun to multiple HostGroup/Iscsi Target issues for remote replication.
- Resolved various documentation inconsistencies.

v3.4.1
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` introduces several new modules and improves existing functionality.

Minor Changes
-------------

- Added back 'mu_number' parameter to the `hv_gad` module.
- Resolved various documentation inconsistencies.

v3.4.0
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` introduces several new modules and improves existing functionality.

Minor Changes
-------------

- Added iSCSI target support for GAD, TrueCopy, HUR, ShadowImage, and Snapshot/ThinImage modules.
- Added new module `hv_ddp_pool_facts` to retrieve DDP-based pool details on VSP One Block storage models.
- Added new module `hv_ddp_pool` to create, update, and delete DDP-based pools on VSP One Block storage models.
- Added support to delete SVOL post-pair deletion for GAD, TrueCopy, HUR, ShadowImage, and Snapshot/ThinImage modules.
- Enhanced `hv_ldev_facts` module to support query parameters.
- Enhanced `hv_shadow_image` module: support for local copy group and copy pair name for shadow image pair management; group management of shadow image pairs.
- Enhanced `hv_snapshot_group` module to support retention period.
- Enhanced `hv_snapshot` module: added copy speed, clones automation, retention period, support for Floating Snapshot, and pair creation with specific or auto-selected SVOL and mirror unit.
- Enhanced `hv_storage_port` module to support attributes like connection, speed, and type.
- Removed gateway connection type from all the modules.

New Modules
-----------

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_ddp_pool - Manages DDP Pools on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_ddp_pool_facts - Get facts of DDP Pools on Hitachi VSP storage systems.

v3.3.0
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` introduces several new modules and improves existing functionality.

Minor Changes
-------------

- Added NVMe-TCP and NVMe-FC support for GAD, TrueCopy, HUR, ShadowImage, and Snapshot/ThinImage modules.
- Added new facts module `hv_external_volume_facts` to retrieve external volume details.
- Added new facts module `hv_iscsi_remote_connection_facts` to retrieve iSCSI remote connection details.
- Added new facts module `hv_quorum_disk_facts` to retrieve quorum disk details.
- Added new facts module `hv_remote_connection_facts` to retrieve remote connection details.
- Added new facts module `hv_user_facts` to retrieve user details.
- Added new facts module `hv_user_group_facts` to retrieve user group details.
- Added new module `hv_external_volume` to create, and delete external volumes.
- Added new module `hv_iscsi_remote_connection` to create, and delete iSCSI remote connections.
- Added new module `hv_quorum_disk` to register, and deregister quorum disks.
- Added new module `hv_remote_connection` to create, update, and delete remote connections.
- Added new module `hv_user_group` to create, update, and delete user groups.
- Added new module `hv_user` to create, update, and delete users.
- The state 'resize' has been changed to 'expand' for `hv_gad`, `hv_hur` and `hv_truecopy` modules to expand the size of the copy pair.
- Updated `hv_snapshot_group_facts` to retrieve all snapshot group details.

Bugfixes
--------

- Added ansible_facts parameter to all the facts modules as per the ansible facts module standard.
- Done some enhancements related to the module documentation like formatting, examples, and descriptions.
- For remote replication pairs, if the free LDEV ID for SVOL was not part of the meta resource group, the pair creation failed. Now the module will automatically select a free LDEV ID from the metadata resource group.
- Made storage_system_info optional field for direct connection type modules.

New Modules
-----------

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_external_volume - Manages External Volumes in the Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_external_volume_facts - Retrieves information about External Volume from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_iscsi_remote_connection - Manages Remote connections through iSCSI ports on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_iscsi_remote_connection_facts - Retrieves Remote connection details from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_quorum_disk - Manages Quorum Disks in the Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_quorum_disk_facts - Retrieves information about Quorum Disks from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_remote_connection - Manages Remote connections on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_remote_connection_facts - Retrieves Remote connection details from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_user - Manages users on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_user_facts - Retrieves user information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_user_group - Manages user groups on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_user_group_facts - Retrieves user group information from Hitachi VSP storage systems.

v3.2.0
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` adds multiple new modules and enhances existing ones.

Minor Changes
-------------

- Added new facts module `hv_disk_drive_facts` to retrieve disk drive details.
- Added new facts module `hv_journal_volume_facts` to retrieve journal volume details.
- Added new facts module `hv_remote_copy_group_facts` to retrieve remote copy group details.
- Added new facts module `hv_remote_storage_registration_facts` to retrieve remote storage registration details.
- Added new facts module `hv_resource_group_facts` to retrieve resource group details.
- Added new facts module `hv_snapshot_group_facts` to retrieve snapshot group details.
- Added new module `hv_cmd_dev` to create, update, and delete command devices.
- Added new module `hv_disk_drive` to change disk drive settings.
- Added new module `hv_journal_volume` to create, update, and delete journal volumes.
- Added new module `hv_nvm_subsystems` to create, update, and delete NVM subsystems.
- Added new module `hv_paritygroup` to create, update, and delete parity groups.
- Added new module `hv_remote_copy_group` to create, update, and delete remote copy groups.
- Added new module `hv_remote_storage_registration` to manage remote storage registration and un-registration.
- Added new module `hv_resource_group_lock` to lock and unlock resource groups.
- Added new module `hv_resource_group` to create, update, and delete resource groups.
- Added new module `hv_snapshot_group` to create, update, and delete snapshots in units of snapshot groups.
- Added warnings for unsupported OOB features.
- Enhanced log messages.
- Introduced usage information collection to AWS with user consent.
- Updated `hv_gad_facts` to add GAD Pair facts for direct connection type.
- Updated `hv_gad` to support multiple operations for GAD pair for direct connection type, increased GAD pair volume size support, and enhanced SVOL naming.
- Updated `hv_hg` to add auto-generated name for hostgroup creation.
- Updated `hv_hur_fact` to add HUR Pair facts for direct connection type.
- Updated `hv_hur` to support multiple operations for HUR pair for direct connection type and increased HUR pair volume size support.
- Updated `hv_iscsi_target` to add auto-generated name for create iSCSI target task.
- Updated `hv_ldev_facts` to include encryption status in LDEV facts.
- Updated `hv_ldev` to add QoS settings, shredding option, and enhanced LDEV ID setting.
- Updated `hv_snapshot` to enhance SVOL naming logic.
- Updated `hv_storagepool_facts` to include encryption status.
- Updated `hv_system_facts` to add refresh parameter.
- Updated `hv_truecopy_fact` to add TrueCopy pair facts for direct connection type.
- Updated `hv_truecopy` to support multiple operations for TrueCopy pair for direct connection type and enhanced SVOL ID setting.

Bugfixes
--------

- Added missing details to enhance user understanding.
- Improved formatting and structure for better readability.
- Resolved inconsistencies in the documentation.

New Modules
-----------

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_cmd_dev - Manages command devices on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_disk_drive - Changes disk drive settings from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_disk_drive_facts - Retrieves information about hard drives from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_journal_volume_facts - Retrieves information about Journal Volumes from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_nvm_subsystems - Manages NVM subsystems on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_paritygroup - Create, delete parity group from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_remote_copy_group - Manages Remote Copy Group on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_remote_copy_group_facts - Retrieves Remote Copy Groups information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_remote_storage_registration - Manages remote storage registration and unregistration on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_remote_storage_registration_facts - Retrieves remote storage registration information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_resource_group - Manages resource groups on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_resource_group_facts - Retrieves resource group information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_resource_group_lock - Allows the locking and unlocking of resource groups on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_snapshot_group - Manages snapshots in units of snapshot groups on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_snapshot_group_facts - Retrieves snapshot information in units of snapshot groups from Hitachi VSP storage systems.

v3.1.0
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` introduces new modules and improvements to storage management.

Minor Changes
-------------

- Added new facts module `hv_gad_fact` to retrieve GAD pair details.
- Added new facts module `hv_gateway_subscription_facts` to retrieve subscriber details.
- Added new facts module `hv_hur_fact` to retrieve HUR pair details.
- Added new facts module `hv_nvm_subsystems_facts` to retrieve NVM subsystem details.
- Added new facts module `hv_sds_block_vps_fact` to retrieve VPS details.
- Added new facts module `hv_storage_port_facts` to retrieve storage port details.
- Added new facts module `hv_truecopy_facts` to retrieve TrueCopy pair details.
- Added new module `hv_gad` to create, update, and delete GAD pairs.
- Added new module `hv_gateway_unsubscribe_resource` to unsubscribe resources.
- Added new module `hv_hur` to create, update, and delete HUR pairs.
- Added new module `hv_sds_block_vps` to create, update, and delete VPS.
- Added new module `hv_storage_port` to update storage port settings.
- Added new module `hv_storagepool` to create, update, and delete storage pools.
- Added new module `hv_truecopy` to create, update, and delete TrueCopy pairs.
- Renamed module `hv_lun` to `hv_ldev`.
- Renamed parameter `lun` to `ldev`, `pvol` to `primary_volume_id`, `svol` to `secondary_volume_id`.
- Updated `hv_ldev_facts` to retrieve detailed LDEV information.
- Updated `hv_ldev` to enhance deletion and provisioning workflows.
- Updated `hv_sds_block_compute_node_facts` to retrieve Compute Node with NVMe-TCP details.
- Updated `hv_sds_block_compute_node` to manage Compute Node with NVMe-TCP connection.
- Updated `hv_sds_block_volume_facts` to retrieve NVMe-TCP volume details, Compute Node, and QoS information.
- Updated `hv_sds_block_volume` to support QoS settings during volume creation and update.
- Updated `hv_snapshot` to enhance Thin Image creation and management.

New Modules
-----------

Sds Block
~~~~~~~~~

- hitachivantara.vspone_block.sds_block.hv_sds_block_vps - Manages Hitachi SDS block storage system Virtual Private Storages (VPS) volume ADR setting.
- hitachivantara.vspone_block.sds_block.hv_sds_block_vps_facts - Retrieves information about Virtual Private Storages (VPS) of Hitachi SDS block storage system.

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_gad - Manages GAD pairs on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_gad_facts - Retrieves GAD pairs information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_gateway_subscription_facts - Retrieves information about resources of a subscriber on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_gateway_unsubscribe_resource - Manages un-subscription of resources for a subscriber on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_hur - Manages HUR pairs on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_hur_facts - Retrieves HUR information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_nvm_subsystems_facts - Retrieves information about NVM subsystems from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_storage_port - Change the storage port settings in the Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_storagepool - Manage storage pool information on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_truecopy - Manages TrueCopy pairs on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_truecopy_facts - Retrieves TrueCopy pairs information from Hitachi VSP storage systems.

v3.0.1
======

Release Summary
---------------

This bugfix release addresses authentication, compatibility, and data retrieval issues.

Bugfixes
--------

- Fixed LDEV ID retrieval issue in `hv_lun_facts`.
- Fixed compatibility issues with older Python versions.
- Fixed incorrect compute node information retrieval in `hv_sds_block_compute_node_facts`.
- Fixed multiple session authentication issue for direct connect type.

v3.0.0
======

Release Summary
---------------

This minor release of `hitachivantara.vspone_block` introduces new modules for storage and volume management.

Minor Changes
-------------

- Added new facts module `hv_gateway_subscriber_fact`.
- Added new facts module `hv_iscsi_target_facts`.
- Added new facts module `hv_lun_facts`.
- Added new facts module `hv_paritygroup_facts`.
- Added new facts module `hv_sds_block_chap_user_facts`.
- Added new facts module `hv_sds_block_compute_node_facts`.
- Added new facts module `hv_sds_block_storage_system_fact`.
- Added new facts module `hv_sds_block_volume_facts`.
- Added new facts module `hv_shadow_image_pair_facts`.
- Added new facts module `hv_snapshot_facts`.
- Added new facts module `hv_storagepool_facts`.
- Added new facts module `hv_storagesystem_facts`.
- Added new facts module `hv_system_facts`.
- Added new facts module `hv_troubleshooting_facts`.
- Added new facts module `hv_uaig_token_facts`.
- Added new module `hv_gateway_admin_password`.
- Added new module `hv_hg`.
- Added new module `hv_iscsi_target`.
- Added new module `hv_lun`.
- Added new module `hv_sds_block_chap_user`.
- Added new module `hv_sds_block_compute_node`.
- Added new module `hv_sds_block_compute_port_authentication`.
- Added new module `hv_sds_block_volume`.
- Added new module `hv_shadow_image_pair`.
- Added new module `hv_snapshot`.
- Added new module `hv_storagesystem`.

New Modules
-----------

Sds Block
~~~~~~~~~

- hitachivantara.vspone_block.sds_block.hv_sds_block_chap_user - Manages Hitachi SDS block storage system CHAP users.
- hitachivantara.vspone_block.sds_block.hv_sds_block_chap_user_facts - Retrieves information about Hitachi SDS block storage system CHAP users.
- hitachivantara.vspone_block.sds_block.hv_sds_block_compute_node - Manages Hitachi SDS block storage system compute nodes.
- hitachivantara.vspone_block.sds_block.hv_sds_block_compute_node_facts - Retrieves information about Hitachi SDS block storage system compute nodes.
- hitachivantara.vspone_block.sds_block.hv_sds_block_compute_port_authentication - Manages Hitachi SDS block storage system compute port authentication mode settings.
- hitachivantara.vspone_block.sds_block.hv_sds_block_port_facts - Retrieves information about Hitachi SDS block storage system compute ports.
- hitachivantara.vspone_block.sds_block.hv_sds_block_storage_system_facts - Retrieves information about a specific Hitachi SDS block storage system.
- hitachivantara.vspone_block.sds_block.hv_sds_block_volume - Manages Hitachi SDS block storage system volumes.
- hitachivantara.vspone_block.sds_block.hv_sds_block_volume_facts - Retrieves information about Hitachi SDS block storage system volumes.

Vsp
~~~

- hitachivantara.vspone_block.vsp.hv_gateway_admin_password - Updates password of gateway admin on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_gateway_subscriber - Manages subscribers of a partner on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_gateway_subscriber_facts - Retrieves information about subscriber on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_hg - Manages host group on Hitachi VSP storage system.
- hitachivantara.vspone_block.vsp.hv_hg_facts - Retrieves host group information from a specified Hitachi VSP storage system.
- hitachivantara.vspone_block.vsp.hv_iscsi_target - Manages iscsi target on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_iscsi_target_facts - Retrieves information about iscsi targets from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_journal_volume - Create, update, expand, shrink, delete journal volume from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_ldev - Manages logical devices (LDEVs) on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_ldev_facts - Retrieves information about logical devices (LDEVs) from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_paritygroup_facts - retrieves information about parity groups from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_shadow_image_pair - Manages shadow image pairs on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_shadow_image_pair_facts - Retrieves information about shadow image pairs from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_snapshot - Manages snapshots on Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_snapshot_facts - Retrieves snapshot information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_storage_port_facts - Retrieves storage port information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_storagepool_facts - Retrieves storage pool information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_storagesystem - Manages Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_storagesystem_facts - retrieves storage system information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_system_facts - Retrieves system information from Hitachi VSP storage systems.
- hitachivantara.vspone_block.vsp.hv_troubleshooting_facts - Collects the log bundles for Hitachi ansible modules host and Hitachi gateway service host.
- hitachivantara.vspone_block.vsp.hv_uaig_token_facts - Retrieves an API token for the Hitachi gateway service host.
