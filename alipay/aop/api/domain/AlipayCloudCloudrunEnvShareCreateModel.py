#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunEnvShareCreateModel(AlipayModel):
    env_id: Optional[str] = None
    product_code: Optional[str] = None
    share_app_id: Optional[str] = None
