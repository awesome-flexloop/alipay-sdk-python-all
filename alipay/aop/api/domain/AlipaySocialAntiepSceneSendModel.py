#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntiepSceneSendModel(AlipayModel):
    action_biz_info: Optional[str] = None
    action_biz_no: Optional[str] = None
    action_code: Optional[str] = None
    action_time: Optional[str] = None
    request_type: Optional[str] = None
    scene_code: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
