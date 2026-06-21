#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozAuthenticationSmilefaceSendmeSendModel(AlipayModel):
    biz_type: Optional[str] = None
    camp_id: Optional[str] = None
    ext_info: Optional[str] = None
    ftoken: Optional[str] = None
    mini_app_id: Optional[str] = None
    path: Optional[str] = None
