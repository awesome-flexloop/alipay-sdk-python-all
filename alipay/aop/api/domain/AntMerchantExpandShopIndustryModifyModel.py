#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantShopIndustryInfo import MerchantShopIndustryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopIndustryModifyModel(AlipayModel):
    industry_info: Optional[List[MerchantShopIndustryInfo]] = None
    ip_role_id: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
