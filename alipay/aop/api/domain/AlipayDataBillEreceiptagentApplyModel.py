#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataBillEreceiptagentApplyModel(AlipayModel):
    agreement_no: Optional[str] = None
    agreement_type: Optional[str] = None
    end_time: Optional[str] = None
    key: Optional[str] = None
    start_time: Optional[str] = None
    type: Optional[str] = None
