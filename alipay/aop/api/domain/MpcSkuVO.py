#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MpcProperty import MpcProperty
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcSkuVO(AlipayModel):
    barcode: Optional[str] = None
    mpc_sku_id: Optional[str] = None
    original_price: Optional[str] = None
    out_sku_id: Optional[str] = None
    properties: Optional[List[MpcProperty]] = None
    sale_price: Optional[str] = None
    sku_pic: Optional[str] = None
    stock_num: Optional[str] = None
