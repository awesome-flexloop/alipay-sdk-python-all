#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationMallhomeMallorderTransferModel(AlipayModel):
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    digital_poi_id: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_pid: Optional[str] = None
    merchant_smid: Optional[str] = None
    order_no: Optional[str] = None
    order_price: Optional[str] = None
    software_version_no: Optional[str] = None
    store_address: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    trade_no: Optional[str] = None
    trade_price: Optional[str] = None
    trade_time: Optional[str] = None
