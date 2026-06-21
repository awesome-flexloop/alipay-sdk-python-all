#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemOrderDetail import ItemOrderDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeItemorderBuyModel(AlipayModel):
    biz_product: Optional[str] = None
    biz_scene: Optional[str] = None
    buyer_id: Optional[str] = None
    item_order_details: Optional[List[ItemOrderDetail]] = None
    out_order_no: Optional[str] = None
    promo_params: Optional[str] = None
    shop_id: Optional[str] = None
    subject: Optional[str] = None
    timeout: Optional[str] = None
    total_amount: Optional[str] = None
