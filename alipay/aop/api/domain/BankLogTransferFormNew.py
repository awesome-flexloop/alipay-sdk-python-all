#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankLogTransferFormNew(AlipayModel):
    charge_amount: Optional[str] = None
    chargeccy: Optional[str] = None
    crossccy_flag: Optional[str] = None
    exchange: Optional[str] = None
    id: Optional[str] = None
    inst_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    is_recharge_receipt: Optional[str] = None
    memo: Optional[str] = None
    target: Optional[str] = None
    trans_dt: Optional[str] = None
