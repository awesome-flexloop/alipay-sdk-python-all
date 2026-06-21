#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessLicenseInfo import BusinessLicenseInfo
from alipay.aop.api.domain.LifeServiceContactInfo import LifeServiceContactInfo
from alipay.aop.api.domain.SpecialLicenseInfo import SpecialLicenseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopLifeserviceCreateModel(AlipayModel):
    business_license_info: Optional[BusinessLicenseInfo] = None
    contact_info: Optional[LifeServiceContactInfo] = None
    inteop_order_no: Optional[str] = None
    mcc_code: Optional[str] = None
    special_license_info: Optional[List[SpecialLicenseInfo]] = None
