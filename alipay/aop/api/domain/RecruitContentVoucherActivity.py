#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecruitContentConfig import RecruitContentConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitContentVoucherActivity(AlipayModel):
    activity_id: Optional[str] = None
    content_configs: Optional[List[RecruitContentConfig]] = None
