#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCdpAdvertiseCreateModel(AlipayModel):
    action_url: Optional[str] = None
    ad_code: Optional[str] = None
    ad_rules: Optional[str] = None
    content: Optional[str] = None
    content_type: Optional[str] = None
    end_time: Optional[str] = None
    height: Optional[str] = None
    start_time: Optional[str] = None
