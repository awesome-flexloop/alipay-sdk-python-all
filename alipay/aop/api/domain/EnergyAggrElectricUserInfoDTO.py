#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnergyAggrElectricUserInfoDTO(AlipayModel):
    address: Optional[str] = None
    annual_electric_consumption_range: Optional[str] = None
    buy_electric_from_state_grid: Optional[str] = None
    company_name: Optional[str] = None
    contact_name: Optional[str] = None
    contact_num: Optional[str] = None
    electric_account_id: Optional[str] = None
    gmt_create: Optional[str] = None
    payment_type: Optional[str] = None
    province: Optional[str] = None
    social_credit_code: Optional[str] = None
