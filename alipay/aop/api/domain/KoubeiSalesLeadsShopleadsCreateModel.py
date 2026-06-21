#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesLeadsShopleadsCreateModel(AlipayModel):
    address: Optional[str] = None
    branch_name: Optional[str] = None
    brand_id: Optional[str] = None
    category_id: Optional[str] = None
    city_id: Optional[str] = None
    company_name: Optional[str] = None
    contacts_name: Optional[str] = None
    contacts_no: Optional[str] = None
    country_id: Optional[str] = None
    district_id: Optional[str] = None
    ext_info: Optional[str] = None
    head_shop_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    memo: Optional[str] = None
    province_id: Optional[str] = None
    register_date: Optional[str] = None
    request_id: Optional[str] = None
