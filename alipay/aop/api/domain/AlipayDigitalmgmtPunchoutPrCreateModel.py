#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MallReceivePrRequest import MallReceivePrRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtPunchoutPrCreateModel(AlipayModel):
    pur_req: Optional[MallReceivePrRequest] = None
