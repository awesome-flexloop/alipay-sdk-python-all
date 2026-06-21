#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSceneConfigCreateModel(AlipayModel):
    business_scene: Optional[str] = None
    pid: Optional[str] = None
    school_id: Optional[str] = None
    school_std_code: Optional[str] = None
    sign_app_id: Optional[str] = None
