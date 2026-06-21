#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankStagedThresholdInfo(AlipayModel):
    max_threshold_amount: Optional[str] = None
    min_threshold_amount: Optional[str] = None
    price_calc_type: Optional[str] = None
    reduce_amount: Optional[str] = None
