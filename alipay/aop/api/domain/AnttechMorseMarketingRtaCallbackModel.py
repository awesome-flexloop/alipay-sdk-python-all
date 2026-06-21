#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingRtaCallbackModel(AlipayModel):
    campaign_id: Optional[str] = None
    discount_amt: Optional[str] = None
    extend_params: Optional[str] = None
    mobile_sha_256: Optional[str] = None
    out_biz_no: Optional[str] = None
    payment_amt: Optional[str] = None
    resource_id: Optional[str] = None
    trade_date: Optional[str] = None
    trade_no: Optional[str] = None
    trade_total_amt: Optional[str] = None
    trade_type: Optional[str] = None
