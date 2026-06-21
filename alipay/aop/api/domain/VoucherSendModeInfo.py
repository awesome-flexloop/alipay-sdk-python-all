#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherPackageModeInfo import VoucherPackageModeInfo
from alipay.aop.api.domain.VoucherSaleModeInfo import VoucherSaleModeInfo
from alipay.aop.api.domain.VoucherSendRuleInfo import VoucherSendRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherSendModeInfo(AlipayModel):
    delivery_channel_list: Optional[str] = None
    voucher_package_mode_info: Optional[VoucherPackageModeInfo] = None
    voucher_sale_mode_info: Optional[VoucherSaleModeInfo] = None
    voucher_send_mode: Optional[str] = None
    voucher_send_rule_info: Optional[VoucherSendRuleInfo] = None
