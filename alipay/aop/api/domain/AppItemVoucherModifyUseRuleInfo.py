#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemVoucherModifyUseTimeInfo import AppItemVoucherModifyUseTimeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherModifyUseRuleInfo(AlipayModel):
    app_item_voucher_use_time_info: Optional[AppItemVoucherModifyUseTimeInfo] = None
