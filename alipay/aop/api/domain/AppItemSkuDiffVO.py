#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemSkuDiffVO(AlipayModel):
    bar_code: Optional[str] = None
    original_price: Optional[str] = None
    out_sku_id: Optional[str] = None
    sale_price: Optional[str] = None
    sale_status: Optional[str] = None
    sku_modify_type: Optional[str] = None
    stock_num: Optional[str] = None
    thumb_img: Optional[str] = None
