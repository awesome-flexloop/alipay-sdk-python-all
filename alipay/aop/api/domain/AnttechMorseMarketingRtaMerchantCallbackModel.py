#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingRtaMerchantCallbackModel(AlipayModel):
    campaign_id: Optional[str] = None
    commodity_category: Optional[str] = None
    dividend_amt: Optional[str] = None
    mobile_sha_256: Optional[str] = None
    payment_amt: Optional[str] = None
    request_id: Optional[str] = None
    resource_id: Optional[str] = None
    trade_date: Optional[str] = None
    trade_no: Optional[str] = None
    trade_total_amt: Optional[str] = None
    trade_type: Optional[str] = None
