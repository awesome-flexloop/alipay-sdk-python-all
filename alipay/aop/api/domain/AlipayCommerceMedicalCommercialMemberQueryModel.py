#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCommercialMemberQueryModel(AlipayModel):
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_product_id: Optional[str] = None
    sku_id: Optional[str] = None
    user_id: Optional[str] = None
