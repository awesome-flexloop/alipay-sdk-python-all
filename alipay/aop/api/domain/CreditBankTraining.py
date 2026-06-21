#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditBankTraining(AlipayModel):
    experience_time: Optional[str] = None
    have_project_certificate: Optional[str] = None
    inst_name: Optional[str] = None
    project_name: Optional[str] = None
    training_outer_id: Optional[str] = None
