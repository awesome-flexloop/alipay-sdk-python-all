#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicineTagInfo import MedicineTagInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicineStoreInfo(AlipayModel):
    address: Optional[str] = None
    app_store_id: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    distance: Optional[str] = None
    free_shipping_price: Optional[str] = None
    latitude: Optional[str] = None
    logo_image: Optional[str] = None
    longitude: Optional[str] = None
    medical_org_no: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    shipping_fee: Optional[str] = None
    shipping_price: Optional[str] = None
    store_name: Optional[str] = None
    tag_list: Optional[List[MedicineTagInfo]] = None
