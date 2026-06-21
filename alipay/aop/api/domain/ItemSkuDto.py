#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemAttrDto import ItemAttrDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemSkuDto(AlipayModel):
    barcode: Optional[str] = None
    original_price: Optional[str] = None
    out_sku_id: Optional[str] = None
    price_unit: Optional[str] = None
    sale_price: Optional[str] = None
    sale_status: Optional[str] = None
    sku_attrs: Optional[List[ItemAttrDto]] = None
    stock_num: Optional[str] = None
    thumb_img: Optional[str] = None
