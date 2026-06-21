#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsObject import InsObject
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsApplication(AlipayModel):
    biz_data: Optional[str] = None
    copies: Optional[str] = None
    effect_end_time: Optional[str] = None
    effect_start_time: Optional[str] = None
    ins_object: Optional[InsObject] = None
    insured: Optional[InsPerson] = None
    period: Optional[str] = None
    premium: Optional[str] = None
    sum_insured: Optional[str] = None
