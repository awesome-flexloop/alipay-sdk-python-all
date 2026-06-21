#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeBuyerCreditConfirmModel(AlipayModel):
    grant_credit_quota: Optional[str] = None
    grant_operation_no: Optional[str] = None
