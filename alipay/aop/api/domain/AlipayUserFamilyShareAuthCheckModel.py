#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserFamilyShareAuthCheckModel(AlipayModel):
    resource_id: Optional[str] = None
    scene_id: Optional[str] = None
    target_biz_user_id: Optional[str] = None
    target_user_biz_source: Optional[str] = None
    user_id: Optional[str] = None
