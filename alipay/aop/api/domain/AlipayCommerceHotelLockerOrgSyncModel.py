#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelLockerOrgSyncModel(AlipayModel):
    alipay_org_id: Optional[str] = None
    area: Optional[str] = None
    area_code: Optional[str] = None
    brand: Optional[str] = None
    city: Optional[str] = None
    city_code: Optional[str] = None
    isv_org_id: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    memo: Optional[str] = None
    merchant_id: Optional[str] = None
    operators_code: Optional[str] = None
    org_address: Optional[str] = None
    org_group_code: Optional[str] = None
    org_name: Optional[str] = None
    province: Optional[str] = None
    province_code: Optional[str] = None
    scene_type: Optional[str] = None
    shop_id: Optional[str] = None
    telephone: Optional[str] = None
