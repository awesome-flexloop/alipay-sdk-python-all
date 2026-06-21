#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneProdDeputyPaymentBillQuery(AlipayModel):
    deputy_account: Optional[str] = None
    deputy_status: Optional[str] = None
    term: Optional[str] = None
