#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TransferAmount import TransferAmount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoutingPercentDTO(AlipayModel):
    end_bps_val: Optional[str] = None
    onshore_abs_amount: Optional[TransferAmount] = None
    onshore_percent: Optional[str] = None
    start_bps_val: Optional[str] = None
