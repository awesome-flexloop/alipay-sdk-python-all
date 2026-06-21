#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Amount import Amount
from alipay.aop.api.domain.BusinessHour import BusinessHour
from alipay.aop.api.domain.ShopExtendParams import ShopExtendParams
from alipay.aop.api.domain.ShopRating import ShopRating
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelShopSyncModel(AlipayModel):
    address: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None
    business_hours: Optional[List[BusinessHour]] = None
    country_code: Optional[str] = None
    delivery_fee: Optional[Amount] = None
    extend_params: Optional[ShopExtendParams] = None
    external_link_url: Optional[str] = None
    fee: Optional[Amount] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    merchant_id: Optional[str] = None
    out_shop_id: Optional[str] = None
    partner_id: Optional[str] = None
    promotion_text: Optional[str] = None
    rating: Optional[ShopRating] = None
    recommend: Optional[str] = None
    scenarios: Optional[str] = None
    shop_logo_photo: Optional[str] = None
    shop_name: Optional[str] = None
    shop_tags: Optional[str] = None
    status: Optional[str] = None
    store_id: Optional[str] = None
