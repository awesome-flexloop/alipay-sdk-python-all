#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizOpenCommonMerchantLicenseInfo(AlipayModel):
    business_scope: Optional[str] = None
    cert_no: Optional[str] = None
    effective_date: Optional[str] = None
    license_name: Optional[str] = None
    license_pics: Optional[str] = None
    reg_capital: Optional[str] = None
    type: Optional[str] = None
