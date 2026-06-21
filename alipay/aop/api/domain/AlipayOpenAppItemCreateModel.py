#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemAttrVO import AppItemAttrVO
from alipay.aop.api.domain.GuideInfoVO import GuideInfoVO
from alipay.aop.api.domain.ItemDescInfoVO import ItemDescInfoVO
from alipay.aop.api.domain.ItemSkuCreateVO import ItemSkuCreateVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItemCreateModel(AlipayModel):
    attrs: Optional[List[AppItemAttrVO]] = None
    auto_marketing_delivery: Optional[str] = None
    auto_premium_pool: Optional[str] = None
    barcode: Optional[str] = None
    business_model: Optional[str] = None
    category_id: Optional[str] = None
    desc: Optional[str] = None
    desc_info: Optional[ItemDescInfoVO] = None
    direct_path: Optional[str] = None
    guide_info: Optional[List[GuideInfoVO]] = None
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
    skip_algorithm_check: Optional[str] = None
    skus: Optional[List[ItemSkuCreateVO]] = None
    stock_num: Optional[str] = None
    title: Optional[str] = None
