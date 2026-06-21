#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodVidGetModel(AlipayModel):
    alipay_version: Optional[str] = None
    meta_info: Optional[str] = None
    org_code: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
    verify_type: Optional[str] = None
