#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundSettleInfo(AlipayModel):
    bank_code: Optional[str] = None
    cacl_type: Optional[str] = None
    clearing_model: Optional[str] = None
    fund_type: Optional[str] = None
    sign_principal: Optional[str] = None
