#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountBalanceInfo(AlipayModel):
    rule_group_id: Optional[str] = None
    welfare_asset_balance: Optional[str] = None
    welfare_asset_id: Optional[str] = None
