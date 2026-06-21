#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuSpec import SkuSpec
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcLmSkuVO(AlipayModel):
    barcode: Optional[str] = None
    can_sell: Optional[str] = None
    division_code: Optional[str] = None
    fuzzy_quantity: Optional[str] = None
    mark_price: Optional[str] = None
    mpc_item_id: Optional[str] = None
    mpc_sku_id: Optional[str] = None
    platform_price: Optional[str] = None
    price: Optional[str] = None
    shop_id: Optional[str] = None
    sku_pic: Optional[str] = None
    sku_specs: Optional[List[SkuSpec]] = None
    sku_status: Optional[str] = None
