#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WalletInfo(AlipayModel):
    user_wallet_id: Optional[str] = None
    user_wallet_status: Optional[str] = None
    wallet_template_id: Optional[str] = None
