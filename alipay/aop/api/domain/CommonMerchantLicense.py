#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommonMerchantLicense(AlipayModel):
    code: Optional[str] = None
    effective_date: Optional[str] = None
    license_name: Optional[str] = None
    license_type: Optional[str] = None
    license_urls: Optional[str] = None
