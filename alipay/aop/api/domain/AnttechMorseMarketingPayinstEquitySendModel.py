#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingPayinstEquitySendModel(AlipayModel):
    campaign_id: Optional[str] = None
    campaign_ids: Optional[str] = None
    equity_type: Optional[str] = None
    mobile_sha_256: Optional[str] = None
    out_request_id: Optional[str] = None
    resource_id: Optional[str] = None
    send_target_id: Optional[str] = None
