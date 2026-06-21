#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitAssistantMsgContentVO(AlipayModel):
    activity_id: Optional[str] = None
    activity_id_list: Optional[str] = None
    crowd_code: Optional[str] = None
    crowd_type: Optional[str] = None
    multi_coupon: Optional[str] = None
    recommend_text: Optional[str] = None
