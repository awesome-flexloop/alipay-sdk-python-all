#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VideoData import VideoData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataIprVideoCallbackModel(AlipayModel):
    channel: Optional[str] = None
    task_id: Optional[str] = None
    video_list: Optional[List[VideoData]] = None
    video_status: Optional[str] = None
