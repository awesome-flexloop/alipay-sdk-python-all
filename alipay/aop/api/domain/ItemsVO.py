#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountVO import DiscountVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemsVO(AlipayModel):
    amount_discount_item: Optional[str] = None
    amount_item: Optional[str] = None
    app_item_code: Optional[str] = None
    discount: Optional[List[DiscountVO]] = None
    is_mi_item: Optional[str] = None
    is_rx_item: Optional[str] = None
    item_name: Optional[str] = None
    mi_code: Optional[str] = None
    price_original: Optional[str] = None
    price_sale: Optional[str] = None
    quantity_item: Optional[str] = None
    shelf_code: Optional[str] = None
    sku_id: Optional[str] = None
    upc: Optional[str] = None
    weight_item: Optional[str] = None
    weight_unit: Optional[str] = None
