#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityPayeeinfoCreateModel(AlipayModel):
    payee_pid: Optional[str] = None
    payee_settle_mode: Optional[str] = None
