#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BizInfo import BizInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmRobotSessionCreateModel(AlipayModel):
    biz_info: Optional[BizInfo] = None
    robot_code: Optional[str] = None
    scene_code: Optional[str] = None
    stream_output: Optional[str] = None
    visitor_id: Optional[str] = None
    visitor_ip: Optional[str] = None
