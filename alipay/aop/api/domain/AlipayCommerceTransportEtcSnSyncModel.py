#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcSnSyncModel(AlipayModel):
    card_no: Optional[str] = None
    channel: Optional[str] = None
    delivery_time: Optional[str] = None
    device_no: Optional[str] = None
    isv_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_time: Optional[str] = None
    seller_id: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
