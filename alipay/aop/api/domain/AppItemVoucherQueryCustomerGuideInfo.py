#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemVoucherQueryUseGuideInfo import AppItemVoucherQueryUseGuideInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherQueryCustomerGuideInfo(AlipayModel):
    app_item_voucher_use_guide_info: Optional[AppItemVoucherQueryUseGuideInfo] = None
