#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignRuleCrowdCreateModel(AlipayModel):
    mdatacrowdsource: Optional[str] = None
    mpid: Optional[str] = None
    ruledesc: Optional[str] = None
