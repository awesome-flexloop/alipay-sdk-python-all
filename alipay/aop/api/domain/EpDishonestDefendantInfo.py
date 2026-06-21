#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpDishonestDefendantInfo(AlipayModel):
    bzxrdlxqk: Optional[str] = None
    case_no: Optional[str] = None
    case_register_date: Optional[str] = None
    execution_court: Optional[str] = None
    fddbr: Optional[str] = None
    issue_date: Optional[str] = None
    province: Optional[str] = None
    sxbzxrmc: Optional[str] = None
    sxbzxrxw: Optional[str] = None
    sxflwsyw: Optional[str] = None
    zczxyjdw: Optional[str] = None
    zxyjwh: Optional[str] = None
