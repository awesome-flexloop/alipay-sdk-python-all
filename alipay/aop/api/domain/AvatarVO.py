#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AvatarVO(AlipayModel):
    avatar_gltf_info: Optional[str] = None
    avatar_id: Optional[str] = None
    avatar_name: Optional[str] = None
    avatar_type: Optional[str] = None
    default_avatar: Optional[str] = None
    gender: Optional[str] = None
    real_gender: Optional[str] = None
