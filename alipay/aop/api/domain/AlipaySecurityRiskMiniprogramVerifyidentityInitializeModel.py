#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SceneParams import SceneParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskMiniprogramVerifyidentityInitializeModel(AlipayModel):
    account_name: Optional[str] = None
    biz_id: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    scene_params: Optional[SceneParams] = None
    user_id: Optional[str] = None
