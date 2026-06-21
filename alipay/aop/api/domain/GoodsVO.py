#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsVO(AlipayModel):
    addition_desc: Optional[str] = None
    barcode: Optional[str] = None
    biz_status: Optional[str] = None
    box_num: Optional[str] = None
    cainiao_item_code: Optional[str] = None
    category: Optional[str] = None
    category_id: Optional[str] = None
    goods_code: Optional[str] = None
    goods_name: Optional[str] = None
    last_operate_time: Optional[str] = None
    last_operator: Optional[str] = None
    origin_price: Optional[str] = None
    price: Optional[str] = None
    produce_price: Optional[str] = None
    producer_id: Optional[str] = None
    producer_name: Optional[str] = None
    sale_limit: Optional[str] = None
    specifications: Optional[str] = None
    storage_time: Optional[str] = None
    supplier_id: Optional[str] = None
    tax_rate: Optional[str] = None
