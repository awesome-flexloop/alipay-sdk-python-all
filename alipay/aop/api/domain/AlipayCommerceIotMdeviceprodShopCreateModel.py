#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotMdeviceprodShopCreateModel(AlipayModel):
    address: Optional[str] = None
    city: Optional[str] = None
    creator_pid: Optional[str] = None
    district: Optional[str] = None
    ext_info: Optional[str] = None
    industry_category: Optional[str] = None
    merchant_pid: Optional[str] = None
    province: Optional[str] = None
    shop_name: Optional[str] = None
    shop_property: Optional[str] = None
    shop_type: Optional[str] = None
