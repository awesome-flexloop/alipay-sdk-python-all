#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ArrangementBaseVO import ArrangementBaseVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArrangementVORes(AlipayModel):
    ar_base: Optional[ArrangementBaseVO] = None
    ar_bsn_status: Optional[str] = None
    ar_condition: Optional[str] = None
    arrangement_no: Optional[str] = None
