#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunCallcontainerSessionApplyModel(AlipayModel):
    custom_id: Optional[str] = None
    env_id: Optional[str] = None
    parent_app_id: Optional[str] = None
    sp_app_id: Optional[str] = None
