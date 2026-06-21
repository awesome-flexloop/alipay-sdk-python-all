#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishRuleQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    dish_id: Optional[str] = None
    sku_id: Optional[str] = None
