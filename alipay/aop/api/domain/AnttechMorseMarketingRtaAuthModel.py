#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingRtaAuthModel(AlipayModel):
    campaign_ids: Optional[str] = None
    mobile_sha_256: Optional[str] = None
    operation_type: Optional[str] = None
    request_id: Optional[str] = None
    resource_id: Optional[str] = None
