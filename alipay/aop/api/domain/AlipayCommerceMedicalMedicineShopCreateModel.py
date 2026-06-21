#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalShopDeliveryInfo import MedicalShopDeliveryInfo
from alipay.aop.api.domain.MedicalShopMarketingActivity import MedicalShopMarketingActivity
from alipay.aop.api.domain.MedicalShopTag import MedicalShopTag
from alipay.aop.api.domain.MedicalShopTimePeriod import MedicalShopTimePeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedicineShopCreateModel(AlipayModel):
    address: Optional[str] = None
    business_status: Optional[str] = None
    business_time: Optional[List[MedicalShopTimePeriod]] = None
    city_code: Optional[str] = None
    delivery_info: Optional[List[MedicalShopDeliveryInfo]] = None
    district_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    marketing_activity: Optional[List[MedicalShopMarketingActivity]] = None
    medical_org_no: Optional[str] = None
    out_store_id: Optional[str] = None
    poiid: Optional[str] = None
    province_code: Optional[str] = None
    shop_category: Optional[str] = None
    shop_logo: Optional[str] = None
    shop_name: Optional[str] = None
    shop_tags: Optional[List[MedicalShopTag]] = None
    shop_type: Optional[str] = None
    shop_url: Optional[str] = None
