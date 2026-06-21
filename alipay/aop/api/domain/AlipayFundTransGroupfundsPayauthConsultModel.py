#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransGroupfundsPayauthConsultModel(AlipayModel):
    current_user_id: Optional[str] = None
    ext_param: Optional[str] = None
    fund_type: Optional[str] = None
    source: Optional[str] = None
