#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcApplySyncModel(AlipayModel):
    card_expiry_date: Optional[str] = None
    card_no: Optional[str] = None
    card_type: Optional[str] = None
    censor_info: Optional[str] = None
    delivery_code: Optional[str] = None
    delivery_name: Optional[str] = None
    delivery_no: Optional[str] = None
    device_expiry_date: Optional[str] = None
    device_no: Optional[str] = None
    device_status: Optional[str] = None
    device_type: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    order_update_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    reactive_status: Optional[str] = None
