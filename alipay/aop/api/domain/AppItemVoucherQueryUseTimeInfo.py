#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemAbsoluteQueryPeriodInfo import AppItemAbsoluteQueryPeriodInfo
from alipay.aop.api.domain.AppItemRelativeQueryPeriodInfo import AppItemRelativeQueryPeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherQueryUseTimeInfo(AlipayModel):
    app_item_absolute_period_info: Optional[AppItemAbsoluteQueryPeriodInfo] = None
    app_item_relative_period_info: Optional[AppItemRelativeQueryPeriodInfo] = None
    period_type: Optional[str] = None
