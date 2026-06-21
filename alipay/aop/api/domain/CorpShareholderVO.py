#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CorpShareholderTotal import CorpShareholderTotal
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CorpShareholderVO(AlipayModel):
    divestment_date: Optional[str] = None
    shareholder_date: Optional[str] = None
    shareholder_name: Optional[str] = None
    totals: Optional[List[CorpShareholderTotal]] = None
    transfer_date: Optional[str] = None
