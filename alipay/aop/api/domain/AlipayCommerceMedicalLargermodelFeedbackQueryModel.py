#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalLargermodelFeedbackQueryModel(AlipayModel):
    agent_name: Optional[str] = None
    feedback_channel: Optional[str] = None
    scene_code: Optional[str] = None
    service_status: Optional[str] = None
