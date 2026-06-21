#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEduKtSettleinfoQueryModel(AlipayModel):
    bill_date: Optional[str] = None
    partner_pid: Optional[str] = None
    school_no: Optional[str] = None
    smid: Optional[str] = None
