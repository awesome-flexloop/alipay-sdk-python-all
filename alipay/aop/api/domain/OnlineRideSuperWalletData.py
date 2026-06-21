#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OnlineRideSuperWalletData(AlipayModel):
    has_remaining_balance: Optional[str] = None
    super_wallet_status: Optional[str] = None
