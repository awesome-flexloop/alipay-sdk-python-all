#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockDarwinQueryModel(AlipayModel):
    agreement_no: Optional[str] = None
    crowd_id: Optional[str] = None
    scenario: Optional[str] = None
    trace: Optional[str] = None
