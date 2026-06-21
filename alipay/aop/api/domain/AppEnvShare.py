#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppEnvShare(AlipayModel):
    app_type: Optional[str] = None
    description: Optional[str] = None
    env_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    product_code: Optional[str] = None
    share_app_id: Optional[str] = None
    state: Optional[str] = None
