#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsHealthGiftBatchGainSumInsuredResult(AlipayModel):
    admit: Optional[str] = None
    biz_type: Optional[str] = None
    delta_sum_insured: Optional[str] = None
    product_group_biz_type: Optional[str] = None
    source: Optional[str] = None
