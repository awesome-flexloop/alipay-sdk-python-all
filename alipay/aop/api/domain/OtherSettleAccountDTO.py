#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OtherSettleAccountDTO(AlipayModel):
    payee_real_name: Optional[str] = None
    separate_ledger_rate: Optional[str] = None
    settle_account: Optional[str] = None
