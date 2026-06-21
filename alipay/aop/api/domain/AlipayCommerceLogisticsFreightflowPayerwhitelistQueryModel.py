#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowPayerwhitelistQueryModel(AlipayModel):
    allowed_account_type: Optional[str] = None
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    owner_account_no: Optional[str] = None
    owner_account_type: Optional[str] = None
    scene: Optional[str] = None
