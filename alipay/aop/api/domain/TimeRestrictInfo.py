#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherUseTimeRuleInfo import VoucherUseTimeRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimeRestrictInfo(AlipayModel):
    disable_period_info: Optional[List[VoucherUseTimeRuleInfo]] = None
    usable_period_info: Optional[List[VoucherUseTimeRuleInfo]] = None
