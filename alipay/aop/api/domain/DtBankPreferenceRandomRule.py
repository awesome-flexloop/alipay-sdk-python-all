#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DtBankRandomRangeInfo import DtBankRandomRangeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankPreferenceRandomRule(AlipayModel):
    range_info_list: Optional[List[DtBankRandomRangeInfo]] = None
