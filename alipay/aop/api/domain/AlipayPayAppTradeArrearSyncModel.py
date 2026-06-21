#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppTradeArrearSyncModel(AlipayModel):
    biz_scene: Optional[str] = None
    goods_digest: Optional[str] = None
    merchant_name: Optional[str] = None
    trade_no: Optional[str] = None
