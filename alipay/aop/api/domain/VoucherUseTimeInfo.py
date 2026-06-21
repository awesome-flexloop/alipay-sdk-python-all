#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherAbsolutePeriodInfo import VoucherAbsolutePeriodInfo
from alipay.aop.api.domain.VoucherRelativePeriodInfo import VoucherRelativePeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseTimeInfo(AlipayModel):
    absolute_period_info: Optional[VoucherAbsolutePeriodInfo] = None
    period_type: Optional[str] = None
    relative_period_info: Optional[VoucherRelativePeriodInfo] = None
