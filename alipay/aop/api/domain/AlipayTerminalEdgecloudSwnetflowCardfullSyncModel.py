#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudSwnetflowCardfullSyncModel(AlipayModel):
    active_time: Optional[str] = None
    biling_cycle: Optional[str] = None
    card_status: Optional[str] = None
    credential_name: Optional[str] = None
    data_type: Optional[str] = None
    destroy_time: Optional[str] = None
    gprs_status: Optional[str] = None
    icc_id: Optional[str] = None
    imei: Optional[str] = None
    is_over_limit: Optional[str] = None
    last_stop_date: Optional[str] = None
    os_status: Optional[str] = None
    pool_id: Optional[str] = None
    rest_flow_amount: Optional[str] = None
    sw_order_id: Optional[str] = None
    total_flow_amount: Optional[str] = None
    used_flow_amount: Optional[str] = None
    vendor_id: Optional[str] = None
