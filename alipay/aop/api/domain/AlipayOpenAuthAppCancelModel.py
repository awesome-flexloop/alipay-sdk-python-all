#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAuthAppCancelModel(AlipayModel):
    auth_app_id: Optional[str] = None
    auth_scene: Optional[str] = None
    operator_user_id: Optional[str] = None
