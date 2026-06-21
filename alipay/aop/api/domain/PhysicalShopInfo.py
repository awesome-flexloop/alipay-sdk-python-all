#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PhysicalShopInfo(AlipayModel):
    mall_id: Optional[str] = None
    out_shop_num: Optional[str] = None
    physical_shop_id: Optional[str] = None
    physical_shop_name: Optional[str] = None
