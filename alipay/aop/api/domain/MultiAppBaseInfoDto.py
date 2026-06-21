#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiAppBaseInfoDto(AlipayModel):
    app_desc: Optional[str] = None
    app_logo: Optional[str] = None
    app_name: Optional[str] = None
    mini_app_id: Optional[str] = None
    status: Optional[str] = None
