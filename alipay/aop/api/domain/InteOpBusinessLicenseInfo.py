#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteOpBusinessLicenseInfo(AlipayModel):
    business_license_mobile: Optional[str] = None
    business_license_no: Optional[str] = None
    business_license_pic: Optional[str] = None
    date_limitation: Optional[str] = None
    long_term: Optional[str] = None
