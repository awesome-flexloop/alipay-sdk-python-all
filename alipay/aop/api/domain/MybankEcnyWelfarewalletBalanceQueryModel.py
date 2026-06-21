#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyWelfarewalletBalanceQueryModel(AlipayModel):
    partner_abbr_name: Optional[str] = None
    partner_id: Optional[str] = None
    wallet_id: Optional[str] = None
