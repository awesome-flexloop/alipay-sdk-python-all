#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SearchBoxAppInfo import SearchBoxAppInfo
from alipay.aop.api.domain.SearchBoxServiceInfo import SearchBoxServiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSearchBoxModifyModel(AlipayModel):
    box_desc: Optional[str] = None
    box_id: Optional[str] = None
    brand_id: Optional[str] = None
    business_benefit_switch: Optional[str] = None
    business_district_ids: Optional[str] = None
    custom_keywords: Optional[str] = None
    image_id: Optional[str] = None
    image_name: Optional[str] = None
    merchant_id: Optional[str] = None
    module_id: Optional[str] = None
    module_type: Optional[str] = None
    related_accounts: Optional[List[SearchBoxAppInfo]] = None
    service_infos: Optional[List[SearchBoxServiceInfo]] = None
    target_appid: Optional[str] = None
