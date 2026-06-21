#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AvatarAnimationVO(AlipayModel):
    animation_desc: Optional[str] = None
    animation_gltf_url: Optional[str] = None
    animation_name: Optional[str] = None
    animation_type: Optional[str] = None
    avatar_types: Optional[str] = None
    icon: Optional[str] = None
    id: Optional[str] = None
