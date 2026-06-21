#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantStoreShopcodeCreateModel(AlipayModel):
    address: Optional[str] = None
    category_id: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    merchant_logon_id: Optional[str] = None
    operator_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone_no: Optional[str] = None
    province_code: Optional[str] = None
    shop_front_photo: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_no: Optional[str] = None
    smid: Optional[str] = None
    tokens: Optional[str] = None
