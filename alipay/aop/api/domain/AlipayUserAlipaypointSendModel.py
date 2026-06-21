#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAlipaypointSendModel(AlipayModel):
    budget_code: Optional[str] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    partner_biz_no: Optional[str] = None
    point_amount: Optional[str] = None
    user_account: Optional[str] = None
    user_id: Optional[str] = None
