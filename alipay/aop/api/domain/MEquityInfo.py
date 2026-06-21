#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MEquityDisplayInfo import MEquityDisplayInfo
from alipay.aop.api.domain.MEquityUseRule import MEquityUseRule
from alipay.aop.api.domain.MEquityValidInfo import MEquityValidInfo
from alipay.aop.api.domain.MEquityWorthInfo import MEquityWorthInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MEquityInfo(AlipayModel):
    equity_display_info: Optional[MEquityDisplayInfo] = None
    equity_type: Optional[str] = None
    equity_use_rule: Optional[MEquityUseRule] = None
    equity_valid_info: Optional[MEquityValidInfo] = None
    equity_worth_info: Optional[MEquityWorthInfo] = None
