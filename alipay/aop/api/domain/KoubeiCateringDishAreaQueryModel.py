#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishAreaQueryModel(AlipayModel):
    area_id: Optional[str] = None
    area_name: Optional[str] = None
    merchant_id: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    tab_id: Optional[str] = None
