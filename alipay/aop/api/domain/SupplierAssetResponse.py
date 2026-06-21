#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupplierAssetResponse(AlipayModel):
    approval_remark: Optional[str] = None
    approval_status: Optional[str] = None
    approval_status_text: Optional[str] = None
    bluetooth_mode: Optional[str] = None
    bluetooth_mode_text: Optional[str] = None
    contact_address: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_name: Optional[str] = None
    cpu: Optional[str] = None
    device_design_img: Optional[str] = None
    device_design_img_id: Optional[str] = None
    device_img: Optional[str] = None
    device_img_id: Optional[str] = None
    device_name: Optional[str] = None
    device_other_desc: Optional[str] = None
    face_camera: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    item_id: Optional[str] = None
    line_network_mode: Optional[str] = None
    line_network_mode_text: Optional[str] = None
    memory: Optional[str] = None
    min_os_version: Optional[str] = None
    model_number: Optional[str] = None
    network_mode: Optional[str] = None
    network_mode_text: Optional[str] = None
    os_type: Optional[str] = None
    printer: Optional[str] = None
    ram: Optional[str] = None
    rom: Optional[str] = None
    scan_code_mode: Optional[str] = None
    scan_code_read_dista: Optional[str] = None
    screen_dpi: Optional[str] = None
    screen_size: Optional[str] = None
    sdk_auto_file: Optional[str] = None
    sdk_auto_file_id: Optional[str] = None
    sdk_name: Optional[str] = None
    sdk_version: Optional[str] = None
    storage: Optional[str] = None
    supplier_name: Optional[str] = None
    supplier_pid: Optional[str] = None
    supplier_sn: Optional[str] = None
    tranaction_model: Optional[str] = None
    tranaction_model_text: Optional[str] = None
    wifi_mode: Optional[str] = None
    wifi_mode_text: Optional[str] = None
