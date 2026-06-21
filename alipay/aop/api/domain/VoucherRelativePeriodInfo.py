#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TimeRestrictInfo import TimeRestrictInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherRelativePeriodInfo(AlipayModel):
    time_restrict_info: Optional[TimeRestrictInfo] = None
    valid_days_after_receive: Optional[str] = None
    valid_days_relative_type: Optional[str] = None
    wait_days_after_receive: Optional[str] = None
