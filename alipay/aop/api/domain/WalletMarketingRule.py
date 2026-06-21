#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WalletMarketingRule(AlipayModel):
    ma_type: Optional[str] = None
    ma_value: Optional[str] = None
    refund_marketing_account_no: Optional[str] = None
    refund_marketing_amount: Optional[str] = None
