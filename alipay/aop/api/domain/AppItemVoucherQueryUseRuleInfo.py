#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemVoucherQueryUseTimeInfo import AppItemVoucherQueryUseTimeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherQueryUseRuleInfo(AlipayModel):
    app_item_voucher_use_time_info: Optional[AppItemVoucherQueryUseTimeInfo] = None
