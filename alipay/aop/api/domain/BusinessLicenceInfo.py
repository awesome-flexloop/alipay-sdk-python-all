#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessLicenceInfo(AlipayModel):
    business_license_auth_pic: Optional[str] = None
    business_license_city: Optional[str] = None
    business_license_indate: Optional[str] = None
    business_license_is_three_in_one: Optional[str] = None
    business_license_no: Optional[str] = None
    business_license_pic: Optional[str] = None
    business_license_province: Optional[str] = None
    business_scope: Optional[str] = None
    company_address: Optional[str] = None
    company_name: Optional[str] = None
    org_code_certificate_no: Optional[str] = None
    org_code_certificate_pic: Optional[str] = None
