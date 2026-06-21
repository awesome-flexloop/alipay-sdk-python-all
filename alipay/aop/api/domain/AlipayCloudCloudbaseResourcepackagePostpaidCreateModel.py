#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseResourcepackagePostpaidCreateModel(AlipayModel):
    biz_app_id: Optional[str] = None
    env_description: Optional[str] = None
    env_name: Optional[str] = None
    region: Optional[str] = None
