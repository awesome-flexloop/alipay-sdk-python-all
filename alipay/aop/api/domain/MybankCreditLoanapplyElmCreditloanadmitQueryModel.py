#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyElmCreditloanadmitQueryModel(AlipayModel):
    mybk_auth_scene_code: Optional[str] = None
    mybk_auth_token: Optional[str] = None
    open_id: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
