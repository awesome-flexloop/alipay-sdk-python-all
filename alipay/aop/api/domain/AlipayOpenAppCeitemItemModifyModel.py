#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CeAppItemAttrVO import CeAppItemAttrVO
from alipay.aop.api.domain.CeItemDescInfoModifyVO import CeItemDescInfoModifyVO
from alipay.aop.api.domain.CeItemSkuVO import CeItemSkuVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppCeitemItemModifyModel(AlipayModel):
    attrs: Optional[List[CeAppItemAttrVO]] = None
    barcode: Optional[str] = None
    business_model: Optional[str] = None
    category_id: Optional[str] = None
    desc: Optional[str] = None
    desc_info: Optional[CeItemDescInfoModifyVO] = None
    head_img: Optional[str] = None
    image_list: Optional[str] = None
    item_id: Optional[str] = None
    item_type: Optional[str] = None
    original_price: Optional[str] = None
    out_item_id: Optional[str] = None
    path: Optional[str] = None
    price_unit: Optional[str] = None
    sale_price: Optional[str] = None
    sale_status: Optional[str] = None
    skus: Optional[List[CeItemSkuVO]] = None
    stock_num: Optional[str] = None
    title: Optional[str] = None
