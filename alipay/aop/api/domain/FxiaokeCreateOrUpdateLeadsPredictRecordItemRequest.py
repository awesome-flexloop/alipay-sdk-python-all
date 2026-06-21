#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FxiaokeCreateOrUpdateLeadsPredictRecordItemRequest(AlipayModel):
    commodity_cate_code: Optional[str] = None
    contract_amount: Optional[str] = None
    leads_predict_order_currency: Optional[str] = None
    software_subscription_years: Optional[str] = None
