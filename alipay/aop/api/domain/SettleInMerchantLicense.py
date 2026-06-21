#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommonMerchantLicense import CommonMerchantLicense
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleInMerchantLicense(AlipayModel):
    common_merchant_licenses: Optional[List[CommonMerchantLicense]] = None
    mcc_code: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
