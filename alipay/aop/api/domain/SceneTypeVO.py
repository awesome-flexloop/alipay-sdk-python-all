#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneTypeVO(AlipayModel):
    creator: Optional[str] = None
    creator_name: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    last_moder: Optional[str] = None
    modifier: Optional[str] = None
    modifier_name: Optional[str] = None
    scene_type_code: Optional[str] = None
    scene_type_name: Optional[str] = None
    state: Optional[str] = None
    tnt_inst_id: Optional[str] = None
