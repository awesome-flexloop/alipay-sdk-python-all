#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopPageQueryModel(AlipayModel):
    address_version: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    ip_role_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    province_code: Optional[str] = None
