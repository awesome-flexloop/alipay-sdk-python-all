#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInspetprodShielduserQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    encryption_mark_id: Optional[str] = None
    mark_id: Optional[str] = None
