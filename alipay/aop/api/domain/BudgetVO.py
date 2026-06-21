#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BudgetVO(AlipayModel):
    need_repay_total: Optional[str] = None
    nom_int: Optional[str] = None
    nom_prin: Optional[str] = None
    ovd_int: Optional[str] = None
    ovd_int_pen_int: Optional[str] = None
    ovd_prin: Optional[str] = None
    ovd_prin_pen_int: Optional[str] = None
