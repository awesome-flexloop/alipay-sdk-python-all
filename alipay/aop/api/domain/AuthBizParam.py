#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FundLimit import FundLimit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthBizParam(AlipayModel):
    fund_limit_list: Optional[List[FundLimit]] = None
    partner_auth_show_name: Optional[str] = None
