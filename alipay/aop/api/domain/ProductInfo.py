#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductBuyLimitRule import ProductBuyLimitRule
from alipay.aop.api.domain.ProductCategoryInfo import ProductCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductInfo(AlipayModel):
    can_buy_rule: Optional[ProductBuyLimitRule] = None
    can_refund: Optional[str] = None
    can_refund_minute: Optional[str] = None
    category_list: Optional[List[ProductCategoryInfo]] = None
    desc: Optional[str] = None
    end_time: Optional[str] = None
    name: Optional[str] = None
    notice: Optional[str] = None
    origin_price: Optional[str] = None
    out_product_id: Optional[str] = None
    poster: Optional[str] = None
    product_type: Optional[str] = None
    refund_desc: Optional[str] = None
    sale_price: Optional[str] = None
    start_time: Optional[str] = None
    stock_count: Optional[str] = None
    user_name_required: Optional[str] = None
    voucher_type: Optional[str] = None
    voucher_verify_type: Optional[str] = None
