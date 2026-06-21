#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignCertCreateModel(AlipayModel):
    cert_name: Optional[str] = None
    extend_info: Optional[str] = None
    memo: Optional[str] = None
    valid_count: Optional[str] = None
