#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpFinalCaseInfo(AlipayModel):
    case_no: Optional[str] = None
    case_register_date: Optional[str] = None
    end_date: Optional[str] = None
    execution_court: Optional[str] = None
    issue_date: Optional[str] = None
    outstanding_amount: Optional[str] = None
    performed_name: Optional[str] = None
    xzbd: Optional[str] = None
