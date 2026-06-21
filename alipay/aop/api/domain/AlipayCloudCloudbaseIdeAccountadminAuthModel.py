#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseIdeAccountadminAuthModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    auth_bind_id: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    open_id: Optional[str] = None
