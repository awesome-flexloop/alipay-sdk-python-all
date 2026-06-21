#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdInteractiveprodInitializeModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_request_params: Optional[str] = None
    customer_app_id: Optional[str] = None
    need_consult: Optional[str] = None
    open_id: Optional[str] = None
    scene_id: Optional[str] = None
    tenant_id: Optional[str] = None
    user_id: Optional[str] = None
