#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GiveConfigVO import GiveConfigVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AvatarAsianAssetVO(AlipayModel):
    ext_model_info: Optional[str] = None
    give_config: Optional[GiveConfigVO] = None
    give_type: Optional[str] = None
    gltf_url: Optional[str] = None
    gmt_create: Optional[str] = None
    id: Optional[str] = None
    init_behavior: Optional[str] = None
    name: Optional[str] = None
    preview: Optional[str] = None
    reward_status: Optional[str] = None
    tag_name: Optional[str] = None
    type: Optional[str] = None
    type_name: Optional[str] = None
