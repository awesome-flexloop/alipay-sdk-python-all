#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneFinresearchCopilotConsultModel(AlipayModel):
    consult_param: Optional[str] = None
    consult_type: Optional[str] = None
    end_date: Optional[str] = None
    question: Optional[str] = None
    start_date: Optional[str] = None
