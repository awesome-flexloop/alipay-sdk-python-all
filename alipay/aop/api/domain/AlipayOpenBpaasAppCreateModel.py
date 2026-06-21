#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenBpaasAppCreateModel(AlipayModel):
    app_icon_url: Optional[str] = None
    app_introduction: Optional[str] = None
    app_name: Optional[str] = None
    app_package: Optional[str] = None
    app_platform: Optional[str] = None
    app_sign: Optional[str] = None
    app_type: Optional[str] = None
