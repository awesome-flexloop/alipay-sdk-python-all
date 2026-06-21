#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPayContractInfo(AlipayModel):
    draw_end_month: Optional[str] = None
    draw_starting_month: Optional[str] = None
    project_closing_month: Optional[str] = None
    rent_contract_no: Optional[str] = None
    rent_house_address: Optional[str] = None
    rent_pay_end_time: Optional[str] = None
    rent_pay_start_time: Optional[str] = None
    rent_project_no: Optional[str] = None
