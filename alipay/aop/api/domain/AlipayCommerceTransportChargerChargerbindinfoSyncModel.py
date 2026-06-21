#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerChargerbindinfoSyncModel(AlipayModel):
    bind_qrcode: Optional[str] = None
    bind_status: Optional[str] = None
    bind_time: Optional[str] = None
    connector_type: Optional[str] = None
    current_output_type: Optional[str] = None
    equip_id: Optional[str] = None
    equip_imei: Optional[str] = None
    equip_name: Optional[str] = None
    equip_sn: Optional[str] = None
    equip_status: Optional[str] = None
    equip_type_no: Optional[str] = None
    network_data_begin_time: Optional[str] = None
    network_data_end_time: Optional[str] = None
    operator_id: Optional[str] = None
    operator_uid: Optional[str] = None
    rated_current: Optional[str] = None
    rated_power: Optional[str] = None
    rated_voltage: Optional[str] = None
    s_brand_code: Optional[str] = None
    unbind_time: Optional[str] = None
