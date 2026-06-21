#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemAbsolutePeriodInfo import AppItemAbsolutePeriodInfo
from alipay.aop.api.domain.AppItemRelativePeriodInfo import AppItemRelativePeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherUseTimeInfo(AlipayModel):
    app_item_absolute_period_info: Optional[AppItemAbsolutePeriodInfo] = None
    app_item_relative_period_info: Optional[AppItemRelativePeriodInfo] = None
    period_type: Optional[str] = None
