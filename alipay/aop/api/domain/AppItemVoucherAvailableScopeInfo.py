#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherAvailableAppItemInfo import VoucherAvailableAppItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherAvailableScopeInfo(AlipayModel):
    app_item_voucher_available_info_list: Optional[List[VoucherAvailableAppItemInfo]] = None
