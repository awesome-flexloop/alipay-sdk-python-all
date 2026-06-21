#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteOpShopInfo(AlipayModel):
    shop_city_code: Optional[str] = None
    shop_country_code: Optional[str] = None
    shop_detail_address: Optional[str] = None
    shop_district_code: Optional[str] = None
    shop_name: Optional[str] = None
    shop_province_code: Optional[str] = None
    shop_scene_pic: Optional[str] = None
    shop_sign_board_pic: Optional[str] = None
