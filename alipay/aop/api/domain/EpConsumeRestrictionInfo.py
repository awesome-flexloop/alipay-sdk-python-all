#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpConsumeRestrictionInfo(AlipayModel):
    case_no: Optional[str] = None
    case_register_date: Optional[str] = None
    enterprise_information: Optional[str] = None
    execution_court: Optional[str] = None
    issue_date: Optional[str] = None
    xzxfryxm: Optional[str] = None
