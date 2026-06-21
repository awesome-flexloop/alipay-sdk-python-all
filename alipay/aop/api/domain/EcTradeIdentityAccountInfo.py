#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcTradeIdentityAccountInfo(AlipayModel):
    bind_uid: Optional[str] = None
    invalid_reason: Optional[str] = None
    logon_id: Optional[str] = None
    merchant_name: Optional[str] = None
    status: Optional[str] = None
    trade_pid: Optional[str] = None
    trade_shop_id: Optional[str] = None
    type: Optional[str] = None
