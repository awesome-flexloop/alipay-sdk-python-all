#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyLocallifeBlacklistQueryModel(AlipayModel):
    site: Optional[str] = None
    site_user_id: Optional[str] = None
