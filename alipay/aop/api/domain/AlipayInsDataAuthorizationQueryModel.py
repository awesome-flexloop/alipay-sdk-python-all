#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataAuthorizationQueryModel(AlipayModel):
    auth_biz_no: Optional[str] = None
    inst_id: Optional[str] = None
    scene_code: Optional[str] = None
