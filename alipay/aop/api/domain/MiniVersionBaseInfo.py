#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniVersionBaseInfo(AlipayModel):
    app_version: Optional[str] = None
    build_source: Optional[str] = None
    bundle_id: Optional[str] = None
    dev_id: Optional[str] = None
    gray_strategy: Optional[str] = None
    mini_app_id: Optional[str] = None
    status: Optional[str] = None
