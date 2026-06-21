#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemVoucherUseGuideInfo import AppItemVoucherUseGuideInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherCustomerGuideInfo(AlipayModel):
    app_item_voucher_use_guide_info: Optional[AppItemVoucherUseGuideInfo] = None
