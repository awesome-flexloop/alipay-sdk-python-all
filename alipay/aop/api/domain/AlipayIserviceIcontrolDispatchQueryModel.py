#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIcontrolDispatchQueryModel(AlipayModel):
    business_type: Optional[str] = None
    job_id: Optional[str] = None
    question_level: Optional[str] = None
    session_label: Optional[str] = None
