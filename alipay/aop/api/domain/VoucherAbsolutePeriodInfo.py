#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TimeRestrictInfo import TimeRestrictInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAbsolutePeriodInfo(AlipayModel):
    time_restrict_info: Optional[TimeRestrictInfo] = None
    valid_begin_time: Optional[str] = None
    valid_end_time: Optional[str] = None
