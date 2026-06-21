#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallItemDtos(AlipayModel):
    contract_code: Optional[str] = None
    currency_code: Optional[str] = None
    img_url: Optional[str] = None
    item_description: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_url: Optional[str] = None
    mall_category_id: Optional[str] = None
    quantity: Optional[str] = None
    sku_id: Optional[str] = None
    sub_pur_req_id: Optional[str] = None
    supplier_id: Optional[str] = None
    tax_rate: Optional[str] = None
    unit_price: Optional[str] = None
    uom: Optional[str] = None
