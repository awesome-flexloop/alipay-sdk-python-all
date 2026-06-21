#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BizInfo import BizInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmRobotSessionConsultModel(AlipayModel):
    biz_info: Optional[BizInfo] = None
    document_ids: Optional[str] = None
    knowledge_id: Optional[str] = None
    query: Optional[str] = None
    robot_code: Optional[str] = None
    scene_code: Optional[str] = None
    session_id: Optional[str] = None
    visitor_id: Optional[str] = None
