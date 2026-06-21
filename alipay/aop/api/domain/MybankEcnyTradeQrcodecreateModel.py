#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyTradeQrcodecreateModel(AlipayModel):
    amount: Optional[str] = None
    attach_params: Optional[str] = None
    extend_params: Optional[str] = None
    merchant_id: Optional[str] = None
    scene: Optional[str] = None
