#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessLicenseInfo import BusinessLicenseInfo
from alipay.aop.api.domain.SpecialLicenseInfo import SpecialLicenseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopEnterprisecodeCreateModel(AlipayModel):
    business_license_info: Optional[BusinessLicenseInfo] = None
    inteop_order_no: Optional[str] = None
    mcc_code: Optional[str] = None
    special_license_info: Optional[SpecialLicenseInfo] = None
