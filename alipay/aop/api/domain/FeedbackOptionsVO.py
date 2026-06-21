#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FeedbackSuboption import FeedbackSuboption
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FeedbackOptionsVO(AlipayModel):
    primary_class: Optional[str] = None
    primary_class_code: Optional[str] = None
    suboption: Optional[List[FeedbackSuboption]] = None
