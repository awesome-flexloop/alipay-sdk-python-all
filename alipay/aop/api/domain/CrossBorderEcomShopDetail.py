#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SaleInfo import SaleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrossBorderEcomShopDetail(AlipayModel):
    main_business: Optional[str] = None
    off_shelf_num: Optional[str] = None
    on_sale_item_num: Optional[str] = None
    org_name: Optional[str] = None
    platform_id: Optional[str] = None
    reg_no: Optional[str] = None
    sale_details: Optional[List[SaleInfo]] = None
    sell_country_list: Optional[str] = None
    sell_out_item_num: Optional[str] = None
    shop_corp_city: Optional[str] = None
    shop_corp_county: Optional[str] = None
    shop_corp_province: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_open_years: Optional[str] = None
    shop_positive_rating_list: Optional[str] = None
    shop_status: Optional[str] = None
    shop_type: Optional[str] = None
    uscc: Optional[str] = None
