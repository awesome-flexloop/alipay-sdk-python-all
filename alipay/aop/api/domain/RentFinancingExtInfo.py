#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentFile import RentFile
from alipay.aop.api.domain.RentPeriod import RentPeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentFinancingExtInfo(AlipayModel):
    beneficiary_account_number: Optional[str] = None
    beneficiary_bank_name: Optional[str] = None
    beneficiary_name: Optional[str] = None
    buyout_financing_amount: Optional[str] = None
    buyout_financing_period: Optional[RentPeriod] = None
    buyout_repayment_type: Optional[str] = None
    financing_amount: Optional[str] = None
    financing_period: Optional[RentPeriod] = None
    financing_rate: Optional[str] = None
    financing_rent_protocol: Optional[RentFile] = None
    fundraiser_id: Optional[str] = None
    fundraiser_name: Optional[str] = None
    fundraiser_open_id: Optional[str] = None
    invest_id: Optional[str] = None
    invest_open_id: Optional[str] = None
    payee_account: Optional[str] = None
    payee_account_open_id: Optional[str] = None
    payee_memo: Optional[str] = None
    rent_financing_amount: Optional[str] = None
    repayment_type: Optional[str] = None
    start_financing_period: Optional[str] = None
