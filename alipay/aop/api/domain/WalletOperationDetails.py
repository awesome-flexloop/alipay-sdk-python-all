#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WalletOperationDetails(AlipayModel):
    biz_type: Optional[str] = None
    trans_dt: Optional[str] = None
    trans_order: Optional[str] = None
    wallet_trans_amount: Optional[str] = None
