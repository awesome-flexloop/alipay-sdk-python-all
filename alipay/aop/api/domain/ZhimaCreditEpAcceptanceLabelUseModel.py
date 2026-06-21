#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LabelFeedbackDetailModel import LabelFeedbackDetailModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAcceptanceLabelUseModel(AlipayModel):
    feedback_data: Optional[List[LabelFeedbackDetailModel]] = None
    scene_code: Optional[str] = None
