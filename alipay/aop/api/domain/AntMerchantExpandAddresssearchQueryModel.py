#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAddresssearchQueryModel(AlipayModel):
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    name: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    province_code: Optional[str] = None
