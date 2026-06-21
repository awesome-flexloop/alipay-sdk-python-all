#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessContactDTO import BusinessContactDTO
from alipay.aop.api.domain.BusinessLicenseDTO import BusinessLicenseDTO
from alipay.aop.api.domain.BusinessSpecialLicenseDTO import BusinessSpecialLicenseDTO
from alipay.aop.api.domain.BusinessWebAppDTO import BusinessWebAppDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyBusinessPropertyDTO(AlipayModel):
    contacts: Optional[List[BusinessContactDTO]] = None
    extend: Optional[str] = None
    license: Optional[BusinessLicenseDTO] = None
    mcc_code: Optional[str] = None
    mcc_type: Optional[str] = None
    special_license: Optional[List[BusinessSpecialLicenseDTO]] = None
    web_apps: Optional[List[BusinessWebAppDTO]] = None
