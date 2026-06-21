#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignSelfActivityQueryModel(AlipayModel):
    activity_id: Optional[str] = None
    need_use_scope_info: Optional[str] = None
    scene_code: Optional[str] = None
