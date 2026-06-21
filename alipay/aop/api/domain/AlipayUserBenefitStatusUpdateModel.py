#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserBenefitStatusUpdateModel(AlipayModel):
    benefit_id: Optional[str] = None
    benefit_new_flag: Optional[str] = None
    benefit_status: Optional[str] = None
