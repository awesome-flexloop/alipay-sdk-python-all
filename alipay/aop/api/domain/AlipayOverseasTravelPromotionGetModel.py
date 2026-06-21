#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelPromotionGetModel(AlipayModel):
    biz_area_codes: Optional[str] = None
    ch_info: Optional[str] = None
    city_codes: Optional[str] = None
    country_codes: Optional[str] = None
    latitude: Optional[str] = None
    lbs_reverse_level: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    radius: Optional[str] = None
    scene_code: Optional[str] = None
    shop_id: Optional[str] = None
    top_promotion_ids: Optional[str] = None
    unique_id: Optional[str] = None
    user_id: Optional[str] = None
    user_id_type: Optional[str] = None
