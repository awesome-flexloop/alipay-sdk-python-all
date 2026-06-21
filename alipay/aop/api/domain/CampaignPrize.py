#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsultExtendInfo import ConsultExtendInfo
from alipay.aop.api.domain.MultipleCampaignChannel import MultipleCampaignChannel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CampaignPrize(AlipayModel):
    actual_amount: Optional[str] = None
    campaign_channel: Optional[str] = None
    campaign_channel_code: Optional[str] = None
    campaign_id: Optional[str] = None
    consult_extend_info: Optional[ConsultExtendInfo] = None
    idea_content: Optional[str] = None
    idea_type: Optional[str] = None
    link: Optional[str] = None
    max_amount: Optional[str] = None
    min_amount: Optional[str] = None
    multiple_campaign_channel: Optional[List[MultipleCampaignChannel]] = None
    threshold: Optional[str] = None
