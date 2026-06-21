#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationTerminalPowerbankorderFinishModel(AlipayModel):
    extra_param: Optional[str] = None
    out_trade_id: Optional[str] = None
    sn: Optional[str] = None
    status: Optional[str] = None
    trade_id: Optional[str] = None
