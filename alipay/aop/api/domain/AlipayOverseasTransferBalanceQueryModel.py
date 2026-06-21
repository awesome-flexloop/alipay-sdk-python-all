#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTransferBalanceQueryModel(AlipayModel):
    account_alias: Optional[str] = None
    pass_through_info: Optional[str] = None
