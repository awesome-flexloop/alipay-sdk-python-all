#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemAbsoluteModifyPeriodInfo import AppItemAbsoluteModifyPeriodInfo
from alipay.aop.api.domain.AppItemRelativeModifyPeriodInfo import AppItemRelativeModifyPeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherModifyUseTimeInfo(AlipayModel):
    app_item_absolute_period_info: Optional[AppItemAbsoluteModifyPeriodInfo] = None
    app_item_relative_period_info: Optional[AppItemRelativeModifyPeriodInfo] = None
