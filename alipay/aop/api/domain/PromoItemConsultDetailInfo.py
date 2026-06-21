#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoItemConsultDetailInfo(AlipayModel):
    buy_restrict: Optional[str] = None
    item_id: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    promo_amount: Optional[str] = None
    promo_type: Optional[str] = None
    restrict_code: Optional[str] = None
    restrict_reason: Optional[str] = None
    sale_promo_type: Optional[str] = None
    single_consume: Optional[str] = None
    sku_id: Optional[str] = None
