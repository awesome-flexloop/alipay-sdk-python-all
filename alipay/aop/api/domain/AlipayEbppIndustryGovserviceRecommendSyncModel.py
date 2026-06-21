#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FeedbackRecord import FeedbackRecord
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryGovserviceRecommendSyncModel(AlipayModel):
    channel: Optional[str] = None
    feedback_record_list: Optional[List[FeedbackRecord]] = None
    identify_id: Optional[str] = None
    open_id: Optional[str] = None
    pid: Optional[str] = None
    user_id: Optional[str] = None
