#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseMarketStudentApplyModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    app_auth_code: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    biz_token: Optional[str] = None
    open_id: Optional[str] = None
