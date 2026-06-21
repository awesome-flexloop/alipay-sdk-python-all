#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAddressCreateModel(AlipayModel):
    address: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mcc_l_2: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    province_code: Optional[str] = None
    scene: Optional[str] = None
