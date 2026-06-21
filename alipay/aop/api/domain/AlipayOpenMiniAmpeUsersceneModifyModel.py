#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAmpeUsersceneModifyModel(AlipayModel):
    device_id: Optional[str] = None
    disable_scene_id_list: Optional[str] = None
    enable_scene_id_list: Optional[str] = None
    product_id: Optional[str] = None
    user_key: Optional[str] = None
