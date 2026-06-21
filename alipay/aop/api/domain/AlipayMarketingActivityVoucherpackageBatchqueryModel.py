#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityVoucherpackageBatchqueryModel(AlipayModel):
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    voucher_package_purchase_start_time: Optional[str] = None
    voucher_package_status: Optional[str] = None
