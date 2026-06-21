#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAichatHistoryAddModel(AlipayModel):
    answer: Optional[str] = None
    customer_id: Optional[str] = None
    question: Optional[str] = None
    scene_id: Optional[str] = None
    session_id: Optional[str] = None
    source_id: Optional[str] = None
    time: Optional[str] = None
