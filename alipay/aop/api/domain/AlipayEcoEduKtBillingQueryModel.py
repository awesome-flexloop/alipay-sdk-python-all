#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEduKtBillingQueryModel(AlipayModel):
    isv_pid: Optional[str] = None
    out_trade_no: Optional[str] = None
    school_pid: Optional[str] = None
