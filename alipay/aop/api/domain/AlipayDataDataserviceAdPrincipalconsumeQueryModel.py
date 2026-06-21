#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdPrincipalconsumeQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    current: Optional[str] = None
    end_date: Optional[str] = None
    group_condition: Optional[str] = None
    page_size: Optional[str] = None
    principal_tag: Optional[str] = None
    scene_type: Optional[str] = None
    sell_mode: Optional[str] = None
    start_date: Optional[str] = None
