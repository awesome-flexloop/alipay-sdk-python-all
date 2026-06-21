#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AnchorInfo import AnchorInfo
from alipay.aop.api.domain.ProductDetailInfo import ProductDetailInfo
from alipay.aop.api.domain.SaleFeatureInfo import SaleFeatureInfo
from alipay.aop.api.domain.ShopRatingInfo import ShopRatingInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomCompanyFeatureInfo(AlipayModel):
    active_month_past_year: Optional[str] = None
    active_shop_num: Optional[str] = None
    anchor_list: Optional[List[AnchorInfo]] = None
    anchor_num: Optional[str] = None
    business_list: Optional[str] = None
    closed_shop_num: Optional[str] = None
    ent_name: Optional[str] = None
    ent_status: Optional[str] = None
    ent_type: Optional[str] = None
    last_open_date_duration: Optional[str] = None
    main_business: Optional[str] = None
    off_shelf_num: Optional[str] = None
    on_sale_brand_list: Optional[str] = None
    on_sale_brand_num: Optional[str] = None
    on_sale_item_num: Optional[str] = None
    open_date_duration: Optional[str] = None
    operation_shop_num: Optional[str] = None
    person_name: Optional[str] = None
    platform_list: Optional[str] = None
    platform_num: Optional[str] = None
    platform_past_year: Optional[str] = None
    reg_city: Optional[str] = None
    reg_county: Optional[str] = None
    reg_duration: Optional[str] = None
    reg_no: Optional[str] = None
    reg_province: Optional[str] = None
    sale_details: Optional[List[SaleFeatureInfo]] = None
    sell_out_item_num: Optional[str] = None
    shop_num_past_year: Optional[str] = None
    shop_rating_list: Optional[List[ShopRatingInfo]] = None
    standard_amt_top_10_products: Optional[List[ProductDetailInfo]] = None
    standard_volume_top_10_products: Optional[List[ProductDetailInfo]] = None
    uscc: Optional[str] = None
