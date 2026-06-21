#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskReconfirmVerificatecallbackSendModel(AlipayModel):
    account: Optional[str] = None
    app_code: Optional[str] = None
    extend_param: Optional[str] = None
    identify_id: Optional[str] = None
    reauth_type: Optional[str] = None
    reconfirm_result: Optional[str] = None
    scene_code: Optional[str] = None
    um_id: Optional[str] = None
    um_id_token: Optional[str] = None
    user_id: Optional[str] = None
