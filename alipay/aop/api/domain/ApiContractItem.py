#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApiContractGoal import ApiContractGoal
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApiContractItem(AlipayModel):
    actual_due_time: Optional[str] = None
    complete_time: Optional[str] = None
    contract_no: Optional[str] = None
    due_time: Optional[str] = None
    goals: Optional[List[ApiContractGoal]] = None
    item_no: Optional[str] = None
    item_phase: Optional[str] = None
    item_status: Optional[str] = None
    offer_no: Optional[str] = None
    phase_serial_num: Optional[str] = None
    template_no: Optional[str] = None
