#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SaleInfo import SaleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrossBorderEcomCompanyDetail(AlipayModel):
    active_month_past_year: Optional[str] = None
    active_shop_num: Optional[str] = None
    business_list: Optional[str] = None
    closed_shop_num: Optional[str] = None
    ent_name: Optional[str] = None
    ent_status: Optional[str] = None
    ent_type: Optional[str] = None
    max_shop_operation_years: Optional[str] = None
    off_shelf_num: Optional[str] = None
    on_sale_item_num: Optional[str] = None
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
    sale_details: Optional[List[SaleInfo]] = None
    sell_country_list: Optional[str] = None
    sell_out_item_num: Optional[str] = None
    shop_num_past_year: Optional[str] = None
    shop_positive_rating_list: Optional[str] = None
    uscc: Optional[str] = None
