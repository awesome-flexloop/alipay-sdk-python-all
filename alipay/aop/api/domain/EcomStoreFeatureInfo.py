#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductDetailInfo import ProductDetailInfo
from alipay.aop.api.domain.SaleFeatureInfo import SaleFeatureInfo
from alipay.aop.api.domain.ShopRatingInfo import ShopRatingInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomStoreFeatureInfo(AlipayModel):
    anchor_list: Optional[str] = None
    anchor_num: Optional[str] = None
    delivery_city: Optional[str] = None
    delivery_county: Optional[str] = None
    delivery_province: Optional[str] = None
    main_business: Optional[str] = None
    off_shelf_num: Optional[str] = None
    on_sale_brand_list: Optional[str] = None
    on_sale_brand_num: Optional[str] = None
    on_sale_item_num: Optional[str] = None
    org_name: Optional[str] = None
    platform_id: Optional[str] = None
    reg_no: Optional[str] = None
    sale_details: Optional[List[SaleFeatureInfo]] = None
    sell_out_item_num: Optional[str] = None
    shop_city: Optional[str] = None
    shop_close_date: Optional[str] = None
    shop_county: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_open_date: Optional[str] = None
    shop_province: Optional[str] = None
    shop_rating: Optional[ShopRatingInfo] = None
    shop_status: Optional[str] = None
    shop_type: Optional[str] = None
    standard_amt_top_10_products: Optional[List[ProductDetailInfo]] = None
    standard_volume_top_10_products: Optional[List[ProductDetailInfo]] = None
    uscc: Optional[str] = None
