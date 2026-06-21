#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdcampaignFreezefinanceBatchqueryModel(AlipayModel):
    market_target_code: Optional[str] = None
    principal_tag: Optional[str] = None
