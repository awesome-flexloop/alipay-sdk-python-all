#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubAccountBaseInfo import SubAccountBaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAccountBalanceQueryOrder(AlipayModel):
    sub_account_base_info: Optional[SubAccountBaseInfo] = None
