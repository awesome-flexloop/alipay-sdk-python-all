#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CeItemAttrVO import CeItemAttrVO
from alipay.aop.api.domain.CeItemDescInfoVO import CeItemDescInfoVO
from alipay.aop.api.domain.CeItemSkuCreateVO import CeItemSkuCreateVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppCeitemItemCreateModel(AlipayModel):
    attrs: Optional[List[CeItemAttrVO]] = None
    auto_marketing_delivery: Optional[str] = None
    barcode: Optional[str] = None
    business_model: Optional[str] = None
    category_id: Optional[str] = None
    desc: Optional[str] = None
    desc_info: Optional[CeItemDescInfoVO] = None
    head_img: Optional[str] = None
    image_list: Optional[str] = None
    item_details_page_model: Optional[str] = None
    item_type: Optional[str] = None
    original_price: Optional[str] = None
    out_item_id: Optional[str] = None
    path: Optional[str] = None
    price_unit: Optional[str] = None
    sale_price: Optional[str] = None
    sale_status: Optional[str] = None
    skus: Optional[List[CeItemSkuCreateVO]] = None
    stock_num: Optional[str] = None
    title: Optional[str] = None
