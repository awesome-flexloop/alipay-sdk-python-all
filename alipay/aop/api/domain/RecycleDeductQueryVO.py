#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleDeductQueryVO(AlipayModel):
    bind_status: Optional[str] = None
    bind_wallet_id: Optional[str] = None
    bind_wallet_type: Optional[str] = None
    merchant_open_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    second_merchant_open_id: Optional[str] = None
    second_merchant_pid: Optional[str] = None
