#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinCustomerLoginConfirmModel(AlipayModel):
    action: Optional[str] = None
    biz_product: Optional[str] = None
    mode: Optional[str] = None
    password: Optional[str] = None
    user_name: Optional[str] = None
    verify_code: Optional[str] = None
