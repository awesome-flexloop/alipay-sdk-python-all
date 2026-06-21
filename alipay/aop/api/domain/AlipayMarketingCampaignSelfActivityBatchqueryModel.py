#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignSelfActivityBatchqueryModel(AlipayModel):
    need_use_scope_info: Optional[str] = None
    page_number: Optional[str] = None
    page_size: Optional[str] = None
    scene_code: Optional[str] = None
