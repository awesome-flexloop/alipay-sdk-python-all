#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemSkuAttrVO import ItemSkuAttrVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LocalItemSkuQueryVO(AlipayModel):
    attrs: Optional[List[ItemSkuAttrVO]] = None
    original_price: Optional[str] = None
    out_sku_id: Optional[str] = None
    sale_price: Optional[str] = None
    sale_status: Optional[str] = None
    sku_id: Optional[str] = None
    stock_num: Optional[str] = None
    thumb_img_url: Optional[str] = None
