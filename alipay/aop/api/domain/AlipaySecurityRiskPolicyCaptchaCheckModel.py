#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskPolicyCaptchaCheckModel(AlipayModel):
    captcha_bizno: Optional[str] = None
    captcha_id: Optional[str] = None
    captcha_scene: Optional[str] = None
    captcha_token: Optional[str] = None
    consult_data: Optional[str] = None
    extra_data: Optional[str] = None
