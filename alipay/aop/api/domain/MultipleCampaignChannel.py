#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultipleCampaignChannel(AlipayModel):
    campaign_channel: Optional[str] = None
    campaign_channel_code: Optional[str] = None
