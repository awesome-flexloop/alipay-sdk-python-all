#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemVoucherModifySendRuleInfo import AppItemVoucherModifySendRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherModifySendModeInfo(AlipayModel):
    app_item_voucher_send_rule_info: Optional[AppItemVoucherModifySendRuleInfo] = None
