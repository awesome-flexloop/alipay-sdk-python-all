#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCreditAutofinanceLoanApplyModel(AlipayModel):
    area: Optional[str] = None
    backurl: Optional[str] = None
    extparam: Optional[str] = None
    itemid: Optional[str] = None
    orgcode: Optional[str] = None
    outorderno: Optional[str] = None
    uid: Optional[str] = None
    verifyid: Optional[str] = None
    version: Optional[str] = None
