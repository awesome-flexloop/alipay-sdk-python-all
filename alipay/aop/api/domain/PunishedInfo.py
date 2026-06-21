#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PunishedInfo(AlipayModel):
    card_num: Optional[str] = None
    case_code: Optional[str] = None
    case_status: Optional[str] = None
    court_name: Optional[str] = None
    exec_money: Optional[str] = None
    name: Optional[str] = None
    province: Optional[str] = None
    reg_case_date: Optional[str] = None
    type: Optional[str] = None
