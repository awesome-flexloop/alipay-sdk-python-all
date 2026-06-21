#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemVoucherSendRuleInfo import AppItemVoucherSendRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherSendModeInfo(AlipayModel):
    app_item_voucher_send_rule_info: Optional[AppItemVoucherSendRuleInfo] = None
    voucher_send_mode: Optional[str] = None
