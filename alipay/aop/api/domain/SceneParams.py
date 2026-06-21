#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneParams(AlipayModel):
    auth_flag: Optional[str] = None
    call_back_action_code: Optional[str] = None
    env_data: Optional[str] = None
    render_group: Optional[str] = None
