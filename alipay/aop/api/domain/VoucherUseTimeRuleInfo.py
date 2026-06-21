#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DateRuleInfo import DateRuleInfo
from alipay.aop.api.domain.HolidayRuleInfo import HolidayRuleInfo
from alipay.aop.api.domain.WeekRuleInfo import WeekRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseTimeRuleInfo(AlipayModel):
    date_rule_info: Optional[DateRuleInfo] = None
    holiday_rule_info: Optional[HolidayRuleInfo] = None
    rule_type: Optional[str] = None
    week_rule_info: Optional[WeekRuleInfo] = None
