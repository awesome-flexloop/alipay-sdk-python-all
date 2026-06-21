#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FaceMerchantInfo(AlipayModel):
    area_code: Optional[str] = None
    brand_code: Optional[str] = None
    device_mac: Optional[str] = None
    device_num: Optional[str] = None
    geo: Optional[str] = None
    group: Optional[str] = None
    merchant_id: Optional[str] = None
    partner_id: Optional[str] = None
    store_code: Optional[str] = None
    wifimac: Optional[str] = None
    wifiname: Optional[str] = None
