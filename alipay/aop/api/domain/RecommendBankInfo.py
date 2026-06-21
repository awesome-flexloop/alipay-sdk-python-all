#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecommendBankInfo(AlipayModel):
    android_package_name: Optional[str] = None
    android_schema: Optional[str] = None
    bank_code: Optional[str] = None
    bank_icon_url: Optional[str] = None
    bank_name: Optional[str] = None
    enable: Optional[str] = None
    ios_schema: Optional[str] = None
    memo: Optional[str] = None
