#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneDetail(AlipayModel):
    desc: Optional[str] = None
    scene_id: Optional[str] = None
    scene_image: Optional[str] = None
    title: Optional[str] = None
