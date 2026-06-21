#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinCustomerVerifycodeVerifyModel(AlipayModel):
    action: Optional[str] = None
    biz_product: Optional[str] = None
    destination: Optional[str] = None
    verify_code: Optional[str] = None
