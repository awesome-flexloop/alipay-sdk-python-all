#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenCloudAppSetModel(AlipayModel):
    cloud_call_status: Optional[str] = None
    cloud_id: Optional[str] = None
    env_id: Optional[str] = None
    invoke_app_id: Optional[str] = None
