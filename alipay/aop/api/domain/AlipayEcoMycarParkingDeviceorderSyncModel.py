#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingDeviceorderSyncModel(AlipayModel):
    alipay_parking_id: Optional[str] = None
    alipay_supplier_sn: Optional[str] = None
    applicant_alipay_account: Optional[str] = None
    applicant_name: Optional[str] = None
    applicant_phone: Optional[str] = None
    biz_time: Optional[str] = None
    booth_num: Optional[str] = None
    device_num: Optional[str] = None
    device_type: Optional[str] = None
    order_id: Optional[str] = None
    order_state: Optional[str] = None
    pklot_principal_name: Optional[str] = None
    pklot_principal_phone: Optional[str] = None
    receiver_address: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_phone: Optional[str] = None
    remarks: Optional[str] = None
