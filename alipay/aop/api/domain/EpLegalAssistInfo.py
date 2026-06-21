#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpLegalAssistInfo(AlipayModel):
    assignee: Optional[str] = None
    djqx: Optional[str] = None
    djzxzi: Optional[str] = None
    enforcement_actions: Optional[str] = None
    execution_court: Optional[str] = None
    gqdjzt: Optional[str] = None
    gqszqymc: Optional[str] = None
    person_subject_to_enforcement: Optional[str] = None
    publicity_date: Optional[str] = None
    sfxzlx: Optional[str] = None
    stock_right_sum: Optional[str] = None
    zjqxzhi: Optional[str] = None
    zxcdswh: Optional[str] = None
    zxtzswh: Optional[str] = None
