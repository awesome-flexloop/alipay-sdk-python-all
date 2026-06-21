#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherSendGuideInfo import VoucherSendGuideInfo
from alipay.aop.api.domain.VoucherUseGuideInfo import VoucherUseGuideInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherCustomerGuideInfo(AlipayModel):
    voucher_send_guide_info: Optional[VoucherSendGuideInfo] = None
    voucher_use_guide_info: Optional[VoucherUseGuideInfo] = None
