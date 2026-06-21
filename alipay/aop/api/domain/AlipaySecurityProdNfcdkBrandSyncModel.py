#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdNfcdkBrandSyncModel(AlipayModel):
    account_name: Optional[str] = None
    action: Optional[str] = None
    ble_name: Optional[str] = None
    channel: Optional[str] = None
    dk_info: Optional[str] = None
    dk_max_count: Optional[str] = None
    end_time: Optional[str] = None
    key_id: Optional[str] = None
    key_type: Optional[str] = None
    mac: Optional[str] = None
    master_account_no: Optional[str] = None
    master_key_id: Optional[str] = None
    mobile_no: Optional[str] = None
    nfc_info: Optional[str] = None
    protocol_type: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    time: Optional[str] = None
    tuid: Optional[str] = None
