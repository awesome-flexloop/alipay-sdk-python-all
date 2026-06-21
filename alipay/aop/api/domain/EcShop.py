#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TradeIdentityInfo import TradeIdentityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcShop(AlipayModel):
    address: Optional[str] = None
    brand_id: Optional[str] = None
    city_id: Optional[str] = None
    city_name: Optional[str] = None
    distance: Optional[str] = None
    district_id: Optional[str] = None
    district_name: Optional[str] = None
    ec_shop_id: Optional[str] = None
    expense_type_sub_category: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mcc_code_1: Optional[str] = None
    mcc_code_2: Optional[str] = None
    mcc_name_1: Optional[str] = None
    mcc_name_2: Optional[str] = None
    outdoor_img_url: Optional[str] = None
    phone: Optional[str] = None
    poi_id: Optional[str] = None
    province_id: Optional[str] = None
    province_name: Optional[str] = None
    shop_name: Optional[str] = None
    shop_product: Optional[str] = None
    shop_trade_info_list: Optional[TradeIdentityInfo] = None
