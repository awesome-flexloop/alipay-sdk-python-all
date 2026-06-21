#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsOption import InsOption
from alipay.aop.api.domain.InsSumInsured import InsSumInsured
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsLiability(AlipayModel):
    coverage: Optional[str] = None
    disabled: Optional[str] = None
    iop: Optional[str] = None
    iop_premium: Optional[str] = None
    liability_desc: Optional[str] = None
    liability_name: Optional[str] = None
    liability_no: Optional[str] = None
    liability_premium: Optional[str] = None
    liability_rates: Optional[str] = None
    options: Optional[List[InsOption]] = None
    premium: Optional[str] = None
    sum_insured: Optional[InsSumInsured] = None
