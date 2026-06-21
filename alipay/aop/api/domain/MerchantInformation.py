#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantInformation(AlipayModel):
    address: Optional[str] = None
    advance_amount: Optional[str] = None
    city_desc: Optional[str] = None
    collection_settlement: Optional[str] = None
    country_desc: Optional[str] = None
    district_desc: Optional[str] = None
    mcc_code: Optional[str] = None
    mcc_industry_one: Optional[str] = None
    mcc_industry_two: Optional[str] = None
    merchant_name: Optional[str] = None
    mid: Optional[str] = None
    zip_code: Optional[str] = None
