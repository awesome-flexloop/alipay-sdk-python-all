#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LinkedMallItemPropDTO import LinkedMallItemPropDTO
from alipay.aop.api.domain.LinkedMallItemSpecDTO import LinkedMallItemSpecDTO
from alipay.aop.api.domain.LinkedMallSkuDTO import LinkedMallSkuDTO
from alipay.aop.api.domain.LmCategoryVO import LmCategoryVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkedMallItemDTO(AlipayModel):
    brand_name: Optional[str] = None
    can_sell: Optional[str] = None
    category_chain: Optional[List[LmCategoryVO]] = None
    category_leaf_id: Optional[str] = None
    desc_path: Optional[str] = None
    division_code: Optional[str] = None
    fuzzy_quantity: Optional[str] = None
    images: Optional[str] = None
    pic_url: Optional[str] = None
    product_id: Optional[str] = None
    product_specs: Optional[List[LinkedMallItemSpecDTO]] = None
    product_status: Optional[str] = None
    product_type: Optional[str] = None
    properties: Optional[List[LinkedMallItemPropDTO]] = None
    quantity: Optional[str] = None
    shop_id: Optional[str] = None
    skus: Optional[List[LinkedMallSkuDTO]] = None
    sold_quantity: Optional[str] = None
    tax_code: Optional[str] = None
    tax_rate: Optional[str] = None
    title: Optional[str] = None
