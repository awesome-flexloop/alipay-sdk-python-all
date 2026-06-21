#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyArrangementCreateModel(AlipayModel):
    ar_pd_code: Optional[str] = None
    ext_data: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    scene: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
