#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LmCategoryVO import LmCategoryVO
from alipay.aop.api.domain.MpcLmSkuVO import MpcLmSkuVO
from alipay.aop.api.domain.ProductProperty import ProductProperty
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcLMItemVO(AlipayModel):
    attr: Optional[List[ProductProperty]] = None
    brand: Optional[str] = None
    can_sell: Optional[str] = None
    category_chain: Optional[LmCategoryVO] = None
    category_id: Optional[str] = None
    desc_path: Optional[str] = None
    division_code: Optional[str] = None
    fuzzy_quantity: Optional[str] = None
    img_url: Optional[str] = None
    main_pic: Optional[str] = None
    mpc_item_id: Optional[str] = None
    mpc_sku_vo: Optional[List[MpcLmSkuVO]] = None
    product_properties: Optional[List[ProductProperty]] = None
    product_status: Optional[str] = None
    product_type: Optional[str] = None
    shop_id: Optional[str] = None
    sold_quantity: Optional[str] = None
    tax_code: Optional[str] = None
    tax_rate: Optional[str] = None
    title: Optional[str] = None
