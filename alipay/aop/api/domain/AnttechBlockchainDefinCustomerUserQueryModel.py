#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinCustomerUserQueryModel(AlipayModel):
    biz_product: Optional[str] = None
    role_type: Optional[str] = None
    user_email: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
