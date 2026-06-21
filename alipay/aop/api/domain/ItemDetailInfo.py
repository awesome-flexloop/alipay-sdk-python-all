#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PromoItemExtInfo import PromoItemExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemDetailInfo(AlipayModel):
    ext_info: Optional[PromoItemExtInfo] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
