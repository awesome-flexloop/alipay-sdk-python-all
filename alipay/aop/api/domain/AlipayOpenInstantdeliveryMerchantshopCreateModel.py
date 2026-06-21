#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenInstantdeliveryMerchantshopCreateModel(AlipayModel):
    contact_name: Optional[str] = None
    detail_address: Optional[str] = None
    enterprise_city: Optional[str] = None
    enterprise_district: Optional[str] = None
    enterprise_province: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone: Optional[str] = None
    poiid: Optional[str] = None
    shop_category: Optional[str] = None
    shop_name: Optional[str] = None
    shop_no: Optional[str] = None
