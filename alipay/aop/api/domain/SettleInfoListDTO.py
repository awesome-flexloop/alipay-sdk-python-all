#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleInfoListDTO(AlipayModel):
    fail_reason: Optional[str] = None
    separate_ledger_rate: Optional[str] = None
    settle_amount: Optional[str] = None
    settle_role: Optional[str] = None
    settle_status: Optional[str] = None
    settle_time: Optional[str] = None
    trans_in: Optional[str] = None
    trans_in_type: Optional[str] = None
