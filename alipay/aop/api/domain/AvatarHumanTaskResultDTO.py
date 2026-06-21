#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AvatarHumanTaskResultDTO(AlipayModel):
    duration: Optional[str] = None
    error_msg: Optional[str] = None
    final_video_url: Optional[str] = None
    id: Optional[str] = None
    preview: Optional[str] = None
    status: Optional[str] = None
    video_name: Optional[str] = None
    video_type: Optional[str] = None
