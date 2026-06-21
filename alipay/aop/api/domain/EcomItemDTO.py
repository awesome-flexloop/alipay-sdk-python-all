#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcomItemExtendDetailDTO import EcomItemExtendDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomItemDTO(AlipayModel):
    alipay_item_id: Optional[str] = None
    buyout_money: Optional[str] = None
    cat_order_count: Optional[str] = None
    cat_order_refund_exchange_rate: Optional[str] = None
    item_condition: Optional[str] = None
    item_detail: Optional[EcomItemExtendDetailDTO] = None
    item_id: Optional[str] = None
    item_model: Optional[str] = None
    item_pict_url: Optional[str] = None
    item_price: Optional[str] = None
    item_title: Optional[str] = None
    item_value: Optional[str] = None
    leaf_cat_id: Optional[str] = None
    leaf_cat_name: Optional[str] = None
    root_cat_id: Optional[str] = None
    root_cat_name: Optional[str] = None
    sku_amount: Optional[str] = None
    sku_max_price: Optional[str] = None
    sku_min_price: Optional[str] = None
