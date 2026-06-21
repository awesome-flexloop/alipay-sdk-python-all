#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopIndustryLicense import ShopIndustryLicense
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopLicenseModifyModel(AlipayModel):
    audit_license_list: Optional[List[ShopIndustryLicense]] = None
    ip_role_id: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
