#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TechriskInnovateMpcpromoSceneCreateModel(AlipayModel):
    data_list: Optional[str] = None
    position_code: Optional[str] = None
    recommend_type: Optional[str] = None
    scene_description: Optional[str] = None
    scene_project_name: Optional[str] = None
