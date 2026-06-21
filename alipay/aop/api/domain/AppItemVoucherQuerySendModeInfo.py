#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemVoucherQuerySendRuleInfo import AppItemVoucherQuerySendRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherQuerySendModeInfo(AlipayModel):
    app_item_voucher_send_mode_info: Optional[AppItemVoucherQuerySendRuleInfo] = None
    voucher_send_mode: Optional[str] = None
