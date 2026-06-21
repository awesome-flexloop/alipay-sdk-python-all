#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessRelationShopInfo(AlipayModel):
    real_shop_id: Optional[str] = None
    real_shop_no: Optional[str] = None
    shop_category: Optional[str] = None
    shop_name: Optional[str] = None
