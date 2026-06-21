#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEdasMemorySyncModel(AlipayModel):
    data_scene_code: Optional[str] = None
    industry_id: Optional[str] = None
    inst_id: Optional[str] = None
    open_id: Optional[str] = None
    query: Optional[str] = None
    task_id: Optional[str] = None
    user_id: Optional[str] = None
