#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignUserVoucherBatchqueryModel(AlipayModel):
    page_number: Optional[str] = None
    page_size: Optional[str] = None
    voucher_status: Optional[str] = None
