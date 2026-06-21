#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Leaseholds import Leaseholds
from alipay.aop.api.domain.RelatedParties import RelatedParties
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceIncomeLeaseSubmitModel(AlipayModel):
    biz_no: Optional[str] = None
    distribution_pro_no: Optional[str] = None
    lease_contract_file_id: Optional[str] = None
    lease_contract_no: Optional[str] = None
    leaseholds: Optional[List[Leaseholds]] = None
    related_parties: Optional[List[RelatedParties]] = None
    rent_per_period_amount: Optional[str] = None
    rent_settlement_period: Optional[str] = None
    rent_settlement_period_unit: Optional[str] = None
    rent_settlement_type: Optional[str] = None
    rent_summary_amount: Optional[str] = None
    trade_effect_time: Optional[str] = None
    trade_expired_time: Optional[str] = None
