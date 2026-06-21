#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneApplicationOutsideApplyModel(AlipayModel):
    applicant: Optional[InsPerson] = None
    biz_factor: Optional[str] = None
    effect_end_time: Optional[str] = None
    effect_start_time: Optional[str] = None
    insureds: Optional[List[InsPerson]] = None
    out_biz_no: Optional[str] = None
    period: Optional[str] = None
    premium: Optional[str] = None
    prod_code: Optional[str] = None
    source: Optional[str] = None
    sum_insured: Optional[str] = None
