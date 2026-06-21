#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RobotAnswer import RobotAnswer
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QAChatDetail(AlipayModel):
    answer: Optional[RobotAnswer] = None
    answer_type: Optional[str] = None
    chat_uuid: Optional[str] = None
    component_code: Optional[str] = None
    local_timestamp: Optional[str] = None
    query: Optional[str] = None
    vote_type: Optional[str] = None
