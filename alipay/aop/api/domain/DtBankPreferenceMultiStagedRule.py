#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DtBankStagedThresholdInfo import DtBankStagedThresholdInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankPreferenceMultiStagedRule(AlipayModel):
    max_reduce_amount: Optional[str] = None
    staged_discount_list: Optional[List[DtBankStagedThresholdInfo]] = None
